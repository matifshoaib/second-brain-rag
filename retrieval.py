#!/usr/bin/env python3
"""
retrieval.py — turn a question into a set of grounded, relevant chunks.

Pipeline (Phase 3a HYBRID + Phase 3c RERANK):
  1. Embed the query (local Ollama).
  2. SEMANTIC search in ChromaDB (cosine) -> top CAND_K candidates.
  3. KEYWORD search via BM25 over the same chunks -> top CAND_K candidates.
  4. RECIPROCAL RANK FUSION (RRF) merges the two ranked lists (rank-based,
     no score normalisation) -> the fused ordering.
  5. REFUSAL GATE: judged on the best *semantic* similarity only. If it is below
     MIN_SIMILARITY we return nothing — BM25 keyword hits never rescue a chunk
     that semantic search says isn't really in the notes (faithfulness guard).
  6. RERANK (3c): a cross-encoder re-scores the fused top RERANK_POOL pool by
     true query-document relevance and we keep TOP_K. This is the lever for
     sibling-disambiguation ("migration" vs "classical impact" in the same
     module) that neither vectors nor keywords separate.
  7. KNOW-vs-DO routing: in "how do I..." mode, typed how_layer chunks are
     nudged — within the semantic ranks feeding RRF (pool entry) and again on
     the normalised rerank score (final order) — so execution guidance surfaces.
  8. Graph-hop (optional): pull wikilinked neighbours of the top hits.

Each stage degrades cleanly: no cross-encoder -> 3a (hybrid) ordering;
no rank_bm25 / chunks.jsonl -> semantic-only. The system never hard-fails on a
missing optional dependency (one-time warning, then carry on).

Exposes retrieve(query) -> dict for generate.py / app.py.
"""
import re
import json
import heapq
from pathlib import Path

import httpx
import chromadb

from backend import config

# --- optional keyword-retrieval dependency -------------------------------
try:
    from rank_bm25 import BM25Okapi
except Exception:                       # not installed -> semantic-only fallback
    BM25Okapi = None

# --- optional reranker dependency ----------------------------------------
try:
    from sentence_transformers import CrossEncoder
except Exception:                       # not installed -> 3a (hybrid) fallback
    CrossEncoder = None

# --- tunables (override in config/.env if desired) -----------------------
RRF_K          = getattr(config, "RRF_K", 60)               # RRF damping constant
CAND_K         = getattr(config, "HYBRID_CANDIDATES", 20)   # per-retriever pool
HOW_BOOST      = getattr(config, "HOW_BOOST", 0.08)         # know-vs-do nudge (rank/0-1 space)
HYBRID_ENABLED = getattr(config, "HYBRID_ENABLED", True)    # 3a kill-switch
RERANK_ENABLED = getattr(config, "RERANK_ENABLED", True)    # 3c kill-switch
RERANK_POOL    = getattr(config, "RERANK_POOL", 20)         # fused candidates to rerank
RERANK_MODEL   = getattr(config, "RERANK_MODEL", "BAAI/bge-reranker-base")
RERANK_DEVICE  = getattr(config, "RERANK_DEVICE", None)     # None -> auto (mps/cpu)
RERANK_MAXLEN  = getattr(config, "RERANK_MAXLEN", 512)

_HOW_PATTERNS = re.compile(
    r"\b(how do i|how do we|how would i|how to|how should|what should i do|"
    r"steps to|approach to|elicit|specify|design|requirement|"
    r"as a bsa|what do i ask|how can i|"
    # --- diagnostic register ---
    r"what goes wrong|what breaks|what fails|goes wrong when|breaks when|"
    r"fails when|failure mode|failure modes|what happens when|what happens if|"
    r"root cause|symptom|common mistake|common error|pitfall|gotcha|"
    r"why does .{0,30}fail|"
    # --- verification register ---
    r"how do i verify|how do i check|how do i confirm|how do i test|"
    r"how do i validate|how do i prove|how do i audit|how do i know|"
    r"verify that|check whether|check that|confirm that|test that|"
    r"what to look for|red flag|red flags|evidence that|"
    # --- phrasings observed in real working questions (v2) ---
    r"where do i (?:start|look|begin)|where to (?:start|look)|"
    r"what are the usual|usual causes|common causes|common reasons|"
    r"what should .{0,25}\bown\b|who owns|what do i need|what do we tell|"
    r"what did we .{0,15}get wrong|get(?:ting)? wrong|"
    r"what evidence|evidence would|evidence for|"
    r"usually fail|usually fails|often fail|tend to fail|"
    r"what happens to|first thing|"
    r"is that (?:good|bad)|should i be (?:worried|concerned))\b",
    re.IGNORECASE,
)
def _looks_like_how(query: str) -> bool:
    return bool(_HOW_PATTERNS.search(query))


def _embed_query(text: str, client: httpx.Client) -> list:
    r = client.post(
        f"{config.OLLAMA_URL}/api/embeddings",
        json={"model": config.EMBED_MODEL, "prompt": text},
        timeout=120.0,
    )
    r.raise_for_status()
    return r.json()["embedding"]


def _get_collection():
    chroma = chromadb.PersistentClient(path=config.CHROMA_DIR)
    return chroma.get_collection(config.COLLECTION)


def _to_similarity(distance: float) -> float:
    # Chroma cosine 'distance' = 1 - cosine_similarity  ->  similarity = 1 - distance
    return 1.0 - distance


# ------------------------------------------------------------------------
# BM25 keyword index — built once, in memory, from chunks.jsonl
# ------------------------------------------------------------------------
_WORD_RE = re.compile(r"[a-z0-9]+")


def _tokenize(text: str) -> list:
    """Lowercase + split on non-alphanumeric. No stemming (v1, per spec).
    NB: identifiers like 'pacs.008' / 'OSFI E-21' split into ['pacs','008'] /
    ['osfi','e','21'] — still matchable. Identifier-aware tokenisation is a
    cheap future tweak if BM25 under-weights message-type codes."""
    return _WORD_RE.findall(text.lower())


_BM25 = None            # cached {"index","ids","vaults"} | None
_BM25_TRIED = False      # so a failed/absent build only logs once


def _get_bm25():
    """Lazily build the BM25 index from chunks.jsonl and cache it.
    Returns None (and disables hybrid) if the dependency or file is missing."""
    global _BM25, _BM25_TRIED
    if _BM25 is not None or _BM25_TRIED:
        return _BM25
    _BM25_TRIED = True

    if BM25Okapi is None:
        print("[retrieval] WARN: rank_bm25 not installed "
              "(`pip install rank_bm25`); falling back to semantic-only.")
        return None

    chunks_path = Path(getattr(config, "CHUNKS_PATH", "chunks.jsonl"))
    if not chunks_path.exists():
        print(f"[retrieval] WARN: chunks file not found at {chunks_path}; "
              f"falling back to semantic-only.")
        return None

    ids, vaults, corpus = [], [], []
    for line in open(chunks_path, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        c = json.loads(line)
        cid = c.get("chunk_id")
        if cid is None:
            continue
        ids.append(cid)
        vaults.append(c.get("vault", "") or "")
        corpus.append(_tokenize(c.get("text", "") or ""))

    if not corpus:
        print(f"[retrieval] WARN: chunks file {chunks_path} had no usable text; "
              f"semantic-only.")
        return None

    print(f"[retrieval] building BM25 index over {len(corpus)} chunks ...",
          flush=True)
    _BM25 = {"index": BM25Okapi(corpus), "ids": ids, "vaults": vaults}
    print("[retrieval] BM25 index ready.", flush=True)
    return _BM25


def _bm25_topk(query: str, k: int, vault: str | None) -> list:
    """Return up to k chunk_ids ranked by BM25, optionally scoped to a vault.
    Only positive-score chunks are returned (a 0 score = no token overlap)."""
    bm = _get_bm25()
    if bm is None:
        return []
    toks = _tokenize(query)
    if not toks:
        return []
    scores = bm["index"].get_scores(toks)     # aligned to bm["ids"]
    ids, vaults = bm["ids"], bm["vaults"]
    idxs = range(len(scores))
    if vault:
        idxs = [i for i in idxs if vaults[i] == vault]
    top = heapq.nlargest(k, idxs, key=lambda i: scores[i])
    return [ids[i] for i in top if scores[i] > 0.0]


def _rrf_fuse(ranked_lists, k: int = 60) -> dict:
    """Reciprocal Rank Fusion. score(id) = sum 1/(k + rank_i(id)) over the
    lists in which id appears (1-based rank). Pure rank-space; no score
    normalisation needed. Returns {chunk_id: fused_score}."""
    fused: dict = {}
    for lst in ranked_lists:
        for rank, cid in enumerate(lst, 1):
            fused[cid] = fused.get(cid, 0.0) + 1.0 / (k + rank)
    return fused


# ------------------------------------------------------------------------
# Cross-encoder reranker (3c) — loaded once, reused
# ------------------------------------------------------------------------
_RERANKER = None
_RERANKER_TRIED = False


def _get_reranker():
    """Lazily load the cross-encoder. Returns None (disabling 3c) if the
    dependency or model is unavailable — retrieval then stays at 3a ordering."""
    global _RERANKER, _RERANKER_TRIED
    if _RERANKER is not None or _RERANKER_TRIED:
        return _RERANKER
    _RERANKER_TRIED = True
    if CrossEncoder is None:
        print("[retrieval] WARN: sentence-transformers not installed "
              "(`pip install sentence-transformers`); reranker off (3a ordering).")
        return None
    try:
        kw = {"max_length": RERANK_MAXLEN}
        if RERANK_DEVICE:
            kw["device"] = RERANK_DEVICE
        print(f"[retrieval] loading reranker '{RERANK_MODEL}' ...", flush=True)
        _RERANKER = CrossEncoder(RERANK_MODEL, **kw)
        print("[retrieval] reranker ready.", flush=True)
    except Exception as e:
        print(f"[retrieval] WARN: could not load reranker ({e}); 3a ordering.")
        _RERANKER = None
    return _RERANKER


def _assemble(ids, sem_by_id, col):
    """Return {id: {text, metadata, similarity}} for a list of ids, reusing the
    semantic results where present and fetching the rest from Chroma in one get.
    similarity is the semantic value, or None for chunks only BM25 surfaced."""
    recs, need = {}, []
    for cid in ids:
        if cid in sem_by_id:
            s = sem_by_id[cid]
            recs[cid] = {"text": s["text"], "metadata": s["metadata"],
                         "similarity": s["similarity"]}
        else:
            need.append(cid)
    if need:
        try:
            g = col.get(ids=need, include=["documents", "metadatas"])
            for cid, doc, meta in zip(g["ids"], g["documents"], g["metadatas"]):
                recs[cid] = {"text": doc, "metadata": meta, "similarity": None}
        except Exception:
            pass
    return recs


def retrieve(query: str, vault: str | None = None):
    """
    Returns:
      {
        "hits": [ {text, similarity, rank_score, rrf_score, metadata}, ... ],
        "refused": bool,            # True if best SEMANTIC sim below the gate
        "how_mode": bool,           # know-vs-do routing applied
        "hybrid": bool,             # True if BM25 fusion was active this call
        "top_similarity": float,    # best semantic similarity (gate basis)
      }
    """
    col = _get_collection()
    how_mode = _looks_like_how(query)

    with httpx.Client() as client:
        qemb = _embed_query(query, client)

    where = {"vault": vault} if vault else None

    # ---- 1) SEMANTIC candidates ----
    res = col.query(
        query_embeddings=[qemb],
        n_results=max(CAND_K, config.TOP_K),
        where=where,
        include=["documents", "metadatas", "distances"],
    )
    sem_ids = res["ids"][0]               # Chroma always returns ids
    docs    = res["documents"][0]
    metas   = res["metadatas"][0]
    dists   = res["distances"][0]

    sem_by_id = {}
    for cid, doc, meta, dist in zip(sem_ids, docs, metas, dists):
        sem_by_id[cid] = {"text": doc, "metadata": meta,
                          "similarity": _to_similarity(dist)}

    # ---- REFUSAL GATE — best *semantic* similarity only ----
    top_sim = max((s["similarity"] for s in sem_by_id.values()), default=0.0)
    if top_sim < config.MIN_SIMILARITY:
        return {"hits": [], "refused": True, "how_mode": how_mode,
                "hybrid": False, "top_similarity": top_sim}

    # ---- semantic ranking (with know-vs-do boost folded into rank order) ----
    def _sem_key(cid):
        s = sem_by_id[cid]
        b = s["similarity"]
        if how_mode and s["metadata"].get("chunk_type") == "how_layer":
            b += HOW_BOOST
        return b
    sem_ranked_ids = sorted(sem_by_id.keys(), key=_sem_key, reverse=True)

    # ---- 2) BM25 keyword candidates ----
    bm25_ranked_ids = _bm25_topk(query, CAND_K, vault) if HYBRID_ENABLED else []
    hybrid = bool(bm25_ranked_ids)

    # ---- 3) RRF fusion (semantic-only ordering if BM25 inactive) ----
    fused = _rrf_fuse([sem_ranked_ids, bm25_ranked_ids], k=RRF_K)
    # order by fused score, tie-break on semantic similarity (deterministic)
    order = sorted(
        fused.keys(),
        key=lambda cid: (fused[cid], sem_by_id.get(cid, {}).get("similarity", -1.0)),
        reverse=True,
    )

    # ---- 4) RERANK (3c) — cross-encoder re-scores the fused pool ----
    pool_ids = order[: max(RERANK_POOL, config.TOP_K)]
    recs = _assemble(pool_ids, sem_by_id, col)
    pool_ids = [cid for cid in pool_ids if cid in recs]   # keep only resolvable

    reranker = _get_reranker() if RERANK_ENABLED else None
    reranked = False
    if reranker is not None and pool_ids:
        try:
            pairs = [(query, recs[cid]["text"]) for cid in pool_ids]
            scores = [float(s) for s in
                      reranker.predict(pairs, convert_to_numpy=True,
                                       show_progress_bar=False)]
            lo, hi = min(scores), max(scores)
            rng = (hi - lo) or 1.0
            final = {}
            for cid, sc in zip(pool_ids, scores):
                norm = (sc - lo) / rng                    # 0..1 over the pool
                if how_mode and recs[cid]["metadata"].get("chunk_type") == "how_layer":
                    norm += HOW_BOOST                     # preserve know-vs-do
                final[cid] = norm
            chosen = sorted(pool_ids, key=lambda c: final[c], reverse=True)[: config.TOP_K]
            score_for = final
            reranked = True
        except Exception as e:
            print(f"[retrieval] WARN: rerank failed ({e}); using fused order.")
            chosen = order[: config.TOP_K]
            score_for = fused
    else:
        chosen = order[: config.TOP_K]
        score_for = fused

    hits = []
    for cid in chosen:
        r = recs.get(cid) or sem_by_id.get(cid)
        if not r:
            continue
        hits.append({
            "text": r["text"],
            "similarity": r.get("similarity"),       # semantic sim, or None (keyword-only)
            "rank_score": score_for.get(cid),
            "rrf_score": fused.get(cid),
            "metadata": r["metadata"],
            **({"via": "bm25"} if r.get("similarity") is None else {}),
        })

    # ---- GRAPH-HOP — add wikilinked neighbours of the top hits ----
    if config.GRAPH_HOP and hits:
        linked = set()
        for h in hits[:3]:
            wl = h["metadata"].get("wikilinks", "")
            for name in (wl.split(",") if wl else []):
                name = name.strip()
                if name:
                    linked.add(name)
        if linked:
            have = {h["metadata"].get("note_title") for h in hits}
            want = [n for n in linked if n not in have][:4]
            for title in want:
                try:
                    nb = col.get(where={"note_title": title},
                                 limit=1, include=["documents", "metadatas"])
                    if nb["ids"]:
                        hits.append({
                            "text": nb["documents"][0],
                            "similarity": None,        # context-only, not scored
                            "rank_score": None,
                            "rrf_score": None,
                            "metadata": nb["metadatas"][0],
                            "via": "graph-hop",
                        })
                except Exception:
                    pass

    return {"hits": hits, "refused": False, "how_mode": how_mode,
            "hybrid": hybrid, "reranked": reranked, "top_similarity": top_sim}


if __name__ == "__main__":
    import sys
    q = " ".join(sys.argv[1:]) or "how do I handle idempotency in wire payments?"
    out = retrieve(q)
    print(f"query: {q}")
    print(f"how_mode={out['how_mode']}  hybrid={out['hybrid']}  "
          f"reranked={out['reranked']}  refused={out['refused']}  "
          f"top_sim={out['top_similarity']:.3f}")
    for h in out["hits"]:
        m = h["metadata"]
        sim = f"{h['similarity']:.3f}" if h["similarity"] is not None else (
            h.get("via", "hop"))
        print(f"  [{sim:>9}] {m.get('chunk_type'):9} {m.get('note_path')}")

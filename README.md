<div align="center">

# Second Brain RAG

**A local-first retrieval-augmented generation system over a 1,579-note knowledge vault, with a Project tab that raises and drafts the questions a project must answer, and a spaced-repetition Drill that checks me on every note.**

Answers working questions from my own notes — not from training data — with every claim traceable to the note it came from.

![Python](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-FF6B35)
![Ollama](https://img.shields.io/badge/Ollama-local--first-000000)
![Top-1](https://img.shields.io/badge/Top--1-76%25-2ea44f)
![Chunks](https://img.shields.io/badge/chunks-46%2C913-5B21B6)

</div>

---

## Start here

| | |
|---|---|
| **[Guide](docs/GUIDE.md)** | How to use all three tools, commands, and what to do when something looks wrong |
| **[Presentation](docs/second-brain-overview.pptx)** | The same in 17 slides, with screenshots |
| **[Project tab design](docs/PROJECT-MODE.md)** | How it selects, drafts and checks, and why |
| **[Changelog](docs/CHANGELOG.md)** | What was built, and when |
| **[Design book](SECOND-BRAIN-DESIGN-BOOK-v3.md)** | The full story of the first system |

| Tool | Address | For |
|---|---|---|
| Ask | `localhost:8000` | Looking something up |
| Project | `localhost:8000/project` | Preparing requirements and design |
| Drill | `localhost:8010` | Learning and revising |

---

## What it is

An Obsidian vault of 1,579 interlinked notes — payments architecture, ISO 20022 and SWIFT,
financial-crime compliance (AML and sanctions), card security (PCI DSS), AI governance
(ISO/IEC 42001, OWASP agentic risks), enterprise and data architecture, cloud and platform engineering —
made queryable in natural language, with retrieval quality measured rather than assumed.

| | |
|---|---|
| **Notes indexed** | 1,579 across 22 topic vaults |
| **Chunks** | 46,913 — 45,334 content, 1,579 practitioner-layer |
| **Link graph** | 8,750 wikilink edges, traversed at query time |
| **Retrieval** | 76% Top-1 · 86% Top-K on a fixed 21-query evaluation set |
| **Median chunk** | 180 tokens · 84% within the 80–1,000 target band |
| **Default generation** | Local. Nothing leaves the machine unless explicitly selected. |
| **Project drafting** | 392-question catalogue; drafts cite their notes, and code flags numbers the notes do not support |
| **Active recall** | Drill: every note enters spaced repetition, LLM-written questions, answers graded against the note's own key points |

---

## Why build it

General assistants answer from training data. When the question is *"what does my note say
about the LYNX cut-off buffer,"* training data is the wrong source and confident invention is
the failure mode.

This system answers **only** from retrieved notes. It refuses when retrieval quality falls
below threshold, shows the source chunk behind every claim, scores its own faithfulness to
those sources, and explicitly names what the vault does **not** cover rather than filling the
gap from the model's own knowledge.

A second constraint shaped every design decision: the vault holds professional material.
Generation runs locally by default, and the cloud model is opt-in per query.

---

## Architecture

```
Obsidian vault
      │
      ▼
 stamp_apply.py     inject the practitioner layer into a working copy
      │
      ▼
 chunker_v2.py      structure-aware chunking, typed chunks   ->  chunks.jsonl
      │
      ▼
 embed_index.py     Ollama embeddings, 1024-dim              ->  ChromaDB
      │
      ▼
 retrieval.py       semantic -> refusal gate -> BM25 -> RRF -> (rerank) -> graph-hop
      │
      ▼
 generate.py        local or cloud synthesis, faithfulness scoring, gap detection
      │
      ▼
 app.py             FastAPI service + static UI          (port 8000)
   └─ project_mode.py   Project tab: catalogue, drafting, checks, export   (/project)

 chunks.jsonl ──►  quiz/quiz_app.py   Drill: spaced repetition over every note   (port 8010)
```

### The retrieval pipeline

Retrieval decides whether the system is useful, so it carries the most machinery.

**1 · Semantic search.** Cosine similarity over ChromaDB returns a candidate pool.

**2 · Refusal gate.** If the best *semantic* similarity falls below threshold, the system
returns nothing. Keyword hits never rescue a chunk the embedding rejected. An empty answer is
better than a confident wrong one.

**3 · BM25 keyword search.** An in-memory lexical index over the same chunks. Exact technical
tokens — `CBPR+`, `pacs.008`, `IPPROCS`, `SDN` — are precisely what dense embeddings blur.

**4 · Reciprocal Rank Fusion.** Merges the semantic and lexical rankings into one ordering.

**5 · Cross-encoder rerank (off by default).** `BAAI/bge-reranker-base` can reorder the fused
pool with full query–document attention. It measured *worse* than plain RRF on this vault, so it
ships disabled (`RERANK_ENABLED=false`) and stays available for re-evaluation.

**6 · Know-vs-do routing.** A query classifier detects *how do I*, *what goes wrong when*, and
*how do I verify* phrasing, boosting the practitioner layer for those questions only — so
procedural queries surface applied guidance while conceptual queries surface explanation.

**7 · Graph-hop.** Follows wikilinks outward from the top hits to pull adjacent context the
embedding alone would miss. It is why a sanctions question can reach an ISO 20022 note.

### The practitioner layer

Every note carries a structured block in frontmatter, rendered as a callout in Obsidian and
indexed as its own chunk type:

```yaml
bsa_elicit:  "Ask 'how does intraday liquidity get managed against LYNX settlement,
              and what happens at gridlock or window cut-off?'"
bsa_specify: "NFR: the hub SHALL track intraday liquidity against LYNX positions and
              SHALL submit within LYNX operating windows."
bsa_design:  "Forces decisions on liquidity reservation, payment sequencing, and
              settlement-confirmation handling."
bsa_dsib:    "LYNX is a systemically important FMI under central-bank oversight;
              intraday liquidity ties to BCBS 248."
```

Separating *what a thing is* from *what to do about it* lets one note serve both a study
question and a design review, with the router deciding which layer the question wants.

### Answer surface

Every response carries a **faithfulness score** against retrieved sources, a **confidence
label**, and numbered **source cards** naming the note and section. When the vault does not
cover part of a question, the system says so under a `GAPS · NOT IN NOTES` heading rather than
filling the space — and offers to research those gaps externally, clearly tagged as
web-sourced rather than vault-sourced.

---

## The Project tab — every question a project should answer

Ask answers the question I thought of. The Project tab raises the ones I did not.

I name a project and tick what applies. It selects the matching questions from a 392-question
catalogue covering business context, requirements, architecture, data, security, resilience,
payments, AI and more. It looks each one up in the notes, drafts an answer and a testable requirement
with sources, and exports a Word document.

| | |
|---|---|
| **Facts stay with people** | Goals, scope, stakeholders and cost are never answered from notes. They become meeting questions with the role to ask |
| **Numbers are checked in code** | A figure that is not in the cited passages is flagged. So is one copied from a worked example |
| **Disagreements are shown** | Different recovery times or retention periods across the notes are listed side by side, not silently resolved |
| **Known errors are flagged** | Drafts that rely on a statement known to be wrong carry a warning |
| **Resumable** | Runs in the background and survives stops, restarts and daily limits |

Design, checks and limits: [docs/PROJECT-MODE.md](docs/PROJECT-MODE.md).

---

## The Drill — active recall over every note

Retrieval answers questions I already know to ask. The Drill asks the questions instead, so the
vault gets *learned*, not just stored. It reads the same `chunks.jsonl` and runs as its own
service; it never touches the index.

| | |
|---|---|
| **Coverage** | Every note becomes a card (stubs, MOCs, indexes and build trackers excluded). New cards enter at a daily limit, drawn from the least-covered vault first, so every vault keeps moving. |
| **Questions** | Written by the local model from the note's own text. Types rotate per note: explain, apply to a scenario, compare, spot the error — plus elicit, specify, design and regulatory questions drawn from the practitioner layer. Long notes are split into windows and each review uses a different one. |
| **Grading** | The model marks each key point hit / partial / missed and lists factual errors. **The score is computed in code** (hit 1, partial 0.5, minus 12 per error) — not taken from the model — so it cannot be generous. |
| **Scheduling** | SM-2 variant. The score suggests Again / Hard / Good / Easy; I can override with one key, and the next interval is shown under each option. Mastered = next review three weeks or more out. |
| **Latency** | A background worker prepares the next questions while I answer, and steps aside whenever a grade is waiting. |
| **Progress** | Coverage and mastery rings, due count, streak, 7-day forecast, per-vault bars, weakest notes. |

---

## Measured results

Retrieval is evaluated against a fixed query set with known-correct target notes, reported as
Top-1 (correct note ranked first) and Top-K (correct note anywhere in the returned set).

| Configuration | Top-1 | Top-K |
|---|:---:|:---:|
| Semantic only | 67% | 86% |
| **+ BM25 hybrid fusion** | **76%** | **86%** |
| + BM25, vault grown to 1,443 notes | 76% | 86% |
| + BM25, vault grown to 1,478 notes | 76% | 86% |
| + BM25, vault grown to 1,579 notes | 76% | 86% |

```bash
python3 eval_retrieval.py --md report.md
```

### Two findings worth recording

#### Hybrid retrieval was silently disabled in production

`rank_bm25` was not installed. `retrieval.py` degraded gracefully to semantic-only behind a
single warning line, so nothing looked broken — every query returned plausible results, every
evaluation run completed, and the reported accuracy was internally consistent. Half the
retrieval stack had been dark for an unknown period.

Installing the dependency recovered **9 points of Top-1 accuracy with no code change**.

The finding is not really about a dependency. It is about a system reporting success on a
configuration nobody had verified was actually running. Graceful degradation and silent
degradation are the same behaviour seen from different distances.

#### A proposed schema change was rejected on the evidence

Hypothesis: adding two fields to the practitioner layer — `failure` (how this breaks in
production) and `verify` (how to confirm the note is still true) — would improve retrieval for
diagnostic questions.

The fields were authored, stamped, chunked and embedded. Evaluation used two query groups:

- **Group A** — questions answerable *only* from the new fields
- **Group B** — regression controls answerable from unchanged note bodies

**Group A scored 1/6 Top-1 across three separate retrieval configurations** — routing off,
routing widened, BM25 enabled. Group B held at 5/6. The standing baseline was unaffected.

Cause: all fields share a single chunk, so its embedding averages across unrelated topics and
cannot win a focused diagnostic query against 41,240 content chunks. The fields cost nothing
and returned nothing.

The change was confined to the nine-note pilot and **not rolled out** to the vault.
`eval_sanctions.py` holds the A/B harness.

---

## Stack

| Layer | Choice | Rationale |
|---|---|---|
| Vector store | ChromaDB, persistent | Local, serverless, sufficient at this scale |
| Embeddings | Ollama, 1024-dim | Runs offline — vault content never leaves the machine |
| Lexical | `rank_bm25` | Exact technical tokens that embeddings blur |
| Reranker | `BAAI/bge-reranker-base` | Available; off by default after measuring worse than RRF |
| Generation, default | Ollama `qwen3:8b` | Local and private by default |
| Generation, optional | Gemini 3.6 Flash | Stronger synthesis, opt-in per query or per project |
| API | FastAPI + uvicorn | Minimal surface, fast startup |
| Frontend | Static HTML | No build step, no framework churn |
| Project store | SQLite | One local file for projects, drafts and answers |
| Drill store | SQLite (WAL) | One local file for schedule, questions and review history |

---

## Deployment

Runs locally — the RAG app on `localhost:8000`, the Drill on `localhost:8010` — each as a
`launchd` agent that starts at login and restarts on failure.

For remote access both are published as **private services behind Cloudflare Tunnel with Zero
Trust access control** — egress-only, no inbound ports, no static IP, and no VPN client
required on the accessing device. Authentication is enforced at the network edge before any
request reaches the application, with a separate policy per app: the RAG app is shared with a
small allow-list, the Drill is single-user because its review schedule is personal.

---

## Setup

```bash
# 1 · environment
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 2 · configuration
cp .env.example .env
# set EMBED_MODEL, GEN_MODEL, and optionally GEMINI_API_KEY

# 3 · models
ollama serve
ollama pull "$(grep '^EMBED_MODEL=' .env | cut -d= -f2)"
ollama pull qwen3:8b

# 4 · build the index
python3 stamp_apply.py --vault <vault-path> --out <working-copy> --blocks-dir ./batches
python3 chunker_v2.py
python3 embed_index.py

# 5 · run
uvicorn app:app --port 8000
python3 quiz/quiz_app.py            # Drill on :8010 (see quiz/README.md)
```

---

## Security posture

- **No secrets in source.** Configuration reads from environment; `.env` is gitignored.
- **Exceptions are redacted before rendering.** `httpx` embeds the full request URL in its
  exception messages, and some providers pass the API key as a query parameter — so rendering
  a raw exception leaks credentials to the browser on any upstream 5xx. `_safe_err()` strips
  credential patterns before exception text reaches the UI.
- **Vault content is gitignored.** `chunks.jsonl`, `chroma/`, and the vault working copies
  never enter version control.
- **Local by default.** Cloud generation is a deliberate choice per query or per project, never a fallback.
- **Saved projects stay local.** `projects/` is gitignored, and my own answers are never sent to a model.
- **Name redaction before indexing.** An optional, git-ignored `redact.py` rewrites every chunk
  before `chunks.jsonl` is written, so employer, program and system names never reach the index,
  answers or the Drill. The vault itself is untouched. `apply_redaction_to_index.py` pushes a
  rule change into the live index in place — chunk IDs are stable, so existing vectors are
  reused and no re-embed is needed (about two minutes instead of forty).

---

## Repository layout

```
chunker_v2.py        structure-aware chunking, typed chunks
embed_index.py       embedding and index construction
retrieval.py         hybrid retrieval, RRF fusion, rerank, graph-hop
generate.py          answer synthesis, faithfulness scoring, gap detection
app.py               FastAPI service and health endpoint
stamp_apply.py       practitioner-layer injection
eval_retrieval.py    retrieval evaluation harness
eval_sanctions.py    A/B harness for schema experiments
patch_router.py      self-testing patch for the query router
apply_redaction_to_index.py   push redacted text into the live index without re-embedding
prune_index.py                remove vectors whose notes were renamed, deleted or edited
embed_repair.py               embed only the chunks missing from the index
ui/index.html        Ask page
project_mode.py      Project tab: selection, note lookup, drafting, checks, export, API
project_data/        question catalogue, additions and warnings, the two prompts
ui/project.html      Project page
tests/               tests for the Project tab (no model or notes needed)
docs/                guide, Project tab design, changelog, presentation
quiz/                Drill: engine.py (scheduler, generation, grading), quiz_app.py (API),
                     ui/drill.html, launchd template, README
backend/config.py    configuration
```

---

<div align="center">
<sub><b>Muhammad Atif</b> · Senior Business Systems Analyst — payments, ISO 20022, and AI assurance</sub>
</div>

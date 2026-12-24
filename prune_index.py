#!/usr/bin/env python3
"""
prune_index.py - remove vectors that no longer match chunks.jsonl:
  - the chunk is gone (its note was renamed, moved or deleted)
  - the chunk is still there but its text was edited (the id only covers the
    first 80 characters, so an edit further down keeps the same id)
Pair with embed_repair.py, which embeds whatever is then missing:

    .venv/bin/python3 prune_index.py && .venv/bin/python3 embed_repair.py
"""
import json
import sys
import chromadb
from backend import config

LIMIT = 3000          # more edited chunks than this looks like a mistake, not an edit

want = {}
for l in open(config.CHUNKS_PATH, encoding="utf-8"):
    if l.strip():
        c = json.loads(l)
        want[c["chunk_id"]] = c["text"]
col = chromadb.PersistentClient(path=config.CHROMA_DIR).get_collection(config.COLLECTION)
have = col.get(include=[])["ids"]
gone = [i for i in have if i not in want]
keep = [i for i in have if i in want]
edited = []
for i in range(0, len(keep), 500):
    got = col.get(ids=keep[i:i + 500], include=["documents"])
    edited += [k for k, d in zip(got["ids"], got["documents"]) if d != want[k]]
if len(edited) > LIMIT and "--all" not in sys.argv:
    print(f"[prune] {len(edited)} chunks differ from chunks.jsonl, more than the {LIMIT} safety limit. "
          f"Nothing edited was removed. Run with --all to re-embed them.")
    edited = []
stale = gone + edited
for i in range(0, len(stale), 500):
    col.delete(ids=stale[i:i + 500])
left = len(have) - len(stale)
print(f"[prune] index had {len(have)}, chunks.jsonl has {len(want)}: removed {len(gone)} stale and "
      f"{len(edited)} edited, {len(want) - left} to embed")

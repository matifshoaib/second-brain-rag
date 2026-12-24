#!/usr/bin/env python3
"""
Tests for the Project tab. No model, index or notes needed: everything outside
project_mode.py is replaced with a stand-in, in a temporary folder.

Run from the repository root:  .venv/bin/python3 tests/test_project_mode.py
"""
import json
import shutil
import sys
import tempfile
import time
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TMP = Path(tempfile.mkdtemp(prefix="project-test-"))
for name in ("project_mode.py", "project_data", "ui"):
    src = ROOT / name
    (shutil.copytree if src.is_dir() else shutil.copy)(src, TMP / name)

CHUNKS = [("a.md", "RTO is 4 hours. RPO = 0\nFINTRAC requires 7 years"),
          ("b.md", "RTO < 15min. RPO: near-zero\nFINTRAC requires five years"),
          ("c.md", "RTO: 15 minutes\nRetained 7 years (policy choice; FINTRAC minimum is 5)")]
(TMP / "chunks.jsonl").write_text("\n".join(
    json.dumps(dict(chunk_id=str(i), note_path=p, note_title=p, section="S", text=t))
    for i, (p, t) in enumerate(CHUNKS)))

config = types.ModuleType("backend.config")
config.CHUNKS_PATH, config.OLLAMA_URL = str(TMP / "chunks.jsonl"), "http://stand-in"
config.GEN_MODEL, config.GEMINI_MODEL, config.GEMINI_API_KEY = "local", "cloud", ""
backend = types.ModuleType("backend")
backend.config = config
retrieval, generate = types.ModuleType("retrieval"), types.ModuleType("generate")
retrieval.retrieve = lambda q: dict(top_similarity=.8, hits=[
    dict(text=t, similarity=.8, metadata=dict(note_path=p, note_title=p, vault="V", section="S")) for p, t in CHUNKS])
generate._safe_err, generate._extract_json = str, lambda s: None
sys.modules.update({"backend": backend, "backend.config": config, "retrieval": retrieval, "generate": generate})
sys.path.insert(0, str(TMP))

import project_mode as pm                       # noqa: E402
from fastapi import FastAPI                     # noqa: E402

calls = {"n": 0}


def fake_writer(prompt, writer):
    """Answers every question, with one unreadable reply and one skipped question."""
    calls["n"] += 1
    if calls["n"] == 3:
        return "not json"
    ids = [l.split()[2] for l in prompt.splitlines() if l.startswith("=== QUESTION ")]
    return json.dumps(dict(answers=[dict(id=i, coverage="full", answer="Keep it under 4 hours [1], at 99.99 [2].",
                                         requirement="The system shall recover in time.", missing="", conflict="")
                                    for i in ids if not (calls["n"] == 5)]))


pm.call_writer = fake_writer


def wait(pid):
    for _ in range(600):
        p = pm.api_progress(pid)
        if p["job"] in ("done", "paused"):
            return p
        time.sleep(.05)
    raise AssertionError("the run never finished")


def test_catalogue():
    c = pm.catalogue()
    own = [q for q in c["questions"] if not q["added"]]
    assert len(own) == len({q["id"] for q in own}) == 392, len(own)
    assert len({q["area"] for q in own}) == 48
    assert {q["applies"] for q in own} <= set(c["keys"])
    assert all(q["feeds"] in pm.SECTION_OF for q in c["questions"]), "a document section is missing"
    assert len(pm.select(["data", "payments", "pii", "fi"], additions=False)) == 259


def test_values():
    assert pm._norm("<4hrs")[0] == pm._norm("~4 hours")[0] == "4 hours"
    assert pm._norm("60 minutes")[0] == "1 hour" and pm._norm("0 seconds")[0] == "zero"
    rto = next(c for c in pm.find_conflicts({"RES-02"}, set()) if c["topic"].startswith("Recovery"))
    assert [(v["value"], v["count"]) for v in rto["values"]] == [("15 minutes", 2), ("4 hours", 1)]


def test_warnings_skip_corrected_lines():
    assert pm.cautions_for([dict(text=CHUNKS[0][1])])
    assert not pm.cautions_for([dict(text=CHUNKS[2][1])])


def test_draft_checks():
    q, fact = pm.catalogue()["by_id"]["RES-02"], pm.catalogue()["by_id"]["BIZ-02"]
    ev = [dict(n=1, title="t", text="RTO is 4 hours", path="a.md")]
    row = dict(coverage="full", answer="Use 4 hours [1] and 99.9.", requirement="r", missing="", conflict="")
    d = pm.parse_drafts(json.dumps(dict(answers=[dict(row, id="RES-02")])), [(q, ev)])["RES-02"]
    assert (d["unsupported"], d["example"], d["cited"], d["coverage"]) == (["99.9"], ["4"], [1], "full")
    d = pm.parse_drafts(json.dumps(dict(answers=[dict(row, id="RES-02", answer="No source.")])), [(q, ev)])["RES-02"]
    assert d["coverage"] == "partial", "an uncited draft must not count as full"
    d = pm.parse_drafts(json.dumps(dict(answers=[dict(row, id="BIZ-02")])), [(fact, ev)])["BIZ-02"]
    assert d["requirement"] == "" and d["coverage"] == "partial", "facts questions never get a finished answer"


def test_full_run():
    pid = pm.api_new(pm.NewProject(name="Test database", about="x & <y>", keys=["data"]))["id"]
    pm.start(pid)
    wait(pid)
    pm.start(pid)                                # picks up anything skipped
    t = wait(pid)["tally"]
    assert t["waiting"] == 0 and t["total"] == len(pm.select(["data"])), t
    pm.api_item(pid, "RES-02", pm.Mine(mine="My own answer"))
    pm.api_redraft_all(pid, "RES-02,DBX-01")
    wait(pid)
    item = next(i for i in pm.api_get(pid)["items"] if i["id"] == "RES-02")
    assert item["status"] == "mine" and item["mine"] == "My own answer", "a redraft must keep your answer"
    blocks = pm.document(pm.get_project(pid))
    assert "My own answer" in pm.to_md(blocks)
    import io
    import zipfile
    import xml.dom.minidom
    z = zipfile.ZipFile(io.BytesIO(pm.to_docx(blocks)))
    for n in z.namelist():
        xml.dom.minidom.parseString(z.read(n))
    pm.api_delete(pid)
    assert pm.api_list() == []


def test_mounts():
    app = FastAPI()
    app.include_router(pm.router)
    assert "/project" in app.openapi()["paths"] and "/api/project/{pid}/redraft" in app.openapi()["paths"]


if __name__ == "__main__":
    try:
        for name, fn in list(globals().items()):
            if name.startswith("test_"):
                fn()
                print("ok  ", name)
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

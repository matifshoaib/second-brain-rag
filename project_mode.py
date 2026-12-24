#!/usr/bin/env python3
"""
project_mode.py - the Project tab of the Second Brain.

Name a project, tick what applies, and every matching question from the
catalogue is looked up in the notes, drafted with sources, and saved.

Separate from Ask by design:
  - its own page (ui/project.html, served at /project)
  - its own database (projects/projects.db)
  - it only READS the notes index; it never writes to it
  - to remove it: delete the include_router lines in app.py and the switch
    snippet in ui/index.html

Catalogue: project_data/question-catalogue.md (kept exactly as supplied)
Additions: project_data/additions.json (switchable per project)
"""
from __future__ import annotations

import io
import json
import re
import sqlite3
import threading
import time
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

import httpx
from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse, Response
from pydantic import BaseModel, Field

from backend import config

HERE = Path(__file__).resolve().parent
DATA = HERE / "project_data"
STORE = HERE / "projects"
DB = STORE / "projects.db"
PAGE = HERE / "ui" / "project.html"

KEEP_NOTES = 4            # note passages kept per question
PASSAGE_CHARS = 900       # characters of each passage kept
WEAK_SIM = 0.68           # below this the best passage is called a weak match
LOCAL_BATCH, CLOUD_BATCH = 1, 30

router = APIRouter()

# ---------------------------------------------------------------- catalogue
FEEDS = {  # document section -> (heading, feeds that land in it), in export order
    "context": ("Context and scope", ["brief", "scope", "stakeholder-map", "process-model", "glossary"]),
    "requirements": ("Requirements", ["fr", "nfr", "slo", "security-reqs", "interface-contract", "api-spec", "report-spec"]),
    "design": ("Architecture and design", ["architecture", "adr", "data-model", "deploy-plan", "threat-model", "model-card"]),
    "governance": ("Data, privacy and compliance", ["data-governance", "privacy-assessment", "compliance-map", "vendor-assessment"]),
    "delivery": ("Testing, release and transition", ["test-strategy", "eval-plan", "release-plan", "transition-plan"]),
    "run": ("Running and recovering", ["runbook", "dr-plan", "ir-plan"]),
    "risk": ("Risk and cost", ["risk-log", "cost-model"]),
}
SECTION_OF = {f: k for k, (_, fs) in FEEDS.items() for f in fs}
_cat = None


def catalogue() -> dict:
    global _cat
    if _cat:
        return _cat
    text = (DATA / "question-catalogue.md").read_text(encoding="utf-8")
    keys = {}
    m = re.search(r"^Applies-when keys:(.*)$", text, re.M)
    for k, d in re.findall(r"`([\w-]+)`\s+([^;`]+?)(?=[;.]\s|[;.]?$)", m.group(1) if m else ""):
        keys[k] = d.strip().rstrip(".")
    areas, qs, area = {}, [], None
    for line in text.splitlines():
        h = re.match(r"## ([A-Z]+): (.+)", line)
        if h:
            area = h.group(1)
            areas[area] = h.group(2).strip()
        elif re.match(r"\| [A-Z]+-\d+ \|", line):
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            if len(c) != 7:
                raise ValueError(f"Catalogue row {c[0]} has {len(c)} columns, expected 7")
            qs.append(dict(id=c[0], area=area, question=c[1], applies=c[2], feeds=c[3],
                           holds=c[4], sources=c[5], added=False))
    extra = json.loads((DATA / "additions.json").read_text(encoding="utf-8"))
    areas["ADD"] = "Additions (not in your catalogue)"
    for q in extra["questions"]:
        qs.append({**q, "area": "ADD", "added": True})
    rel = {}
    for a, b in extra.get("related", []):
        rel.setdefault(a, []).append(b)
        rel.setdefault(b, []).append(a)
    for q in qs:
        q["related"] = rel.get(q["id"], [])
    _cat = dict(keys=keys, areas=areas, questions=qs, by_id={q["id"]: q for q in qs},
                cautions=[(re.compile(c["when"], re.I), c["text"]) for c in extra["cautions"]],
                corrected=re.compile(extra["corrected"], re.I))
    return _cat


def select(keys, additions=True) -> list:
    want = set(keys) | {"always"}
    return [q for q in catalogue()["questions"]
            if q["applies"] in want and (additions or not q["added"])]


# ---------------------------------------------------------------- database
_dblock = threading.RLock()


def db():
    STORE.mkdir(exist_ok=True)
    ig = STORE / ".gitignore"
    if not ig.exists():
        ig.write_text("*\n")          # saved projects never go to GitHub
    c = sqlite3.connect(DB, timeout=30)
    c.row_factory = sqlite3.Row
    c.executescript("""
    CREATE TABLE IF NOT EXISTS projects(
      id INTEGER PRIMARY KEY, name TEXT NOT NULL, about TEXT DEFAULT '', keys TEXT,
      additions INTEGER DEFAULT 1, writer TEXT DEFAULT 'ollama', created REAL, updated REAL,
      job TEXT DEFAULT 'idle', job_note TEXT DEFAULT '', conflicts TEXT DEFAULT '[]');
    CREATE TABLE IF NOT EXISTS items(
      project INTEGER, qid TEXT, evidence TEXT, top REAL, draft TEXT, draft_by TEXT,
      mine TEXT DEFAULT '', na INTEGER DEFAULT 0, error TEXT DEFAULT '', updated REAL,
      PRIMARY KEY(project, qid));""")
    return c


def run(sql, args=(), one=False):
    with _dblock:
        c = db()
        try:
            cur = c.execute(sql, args)
            rows = [dict(r) for r in cur.fetchall()]
            c.commit()
            last = cur.lastrowid
        finally:
            c.close()
    if one:
        return rows[0] if rows else None
    return rows if sql.lstrip()[:6].upper() == "SELECT" else last


def get_project(pid):
    p = run("SELECT * FROM projects WHERE id=?", (pid,), one=True)
    if not p:
        raise HTTPException(404, "That project does not exist")
    p["keys"] = json.loads(p["keys"] or "[]")
    p["conflicts"] = json.loads(p["conflicts"] or "[]")
    return p


# ---------------------------------------------------------------- note lookup
def find_notes(q: dict, project: dict) -> tuple[list, float]:
    from retrieval import retrieve
    # The question leads; what a good answer holds and the project name steer it.
    r = retrieve(f"{q['question']} {q['holds']}. {project['name']}")
    out, seen = [], set()
    for h in r["hits"]:
        m = h["metadata"]
        path, text = m.get("note_path", ""), (h["text"] or "").strip()
        if not text or path in seen or h.get("via") == "graph-hop":
            continue
        seen.add(path)
        out.append(dict(n=len(out) + 1, title=m.get("note_title", ""), vault=m.get("vault", ""),
                        section=m.get("section", ""), path=path, text=text[:PASSAGE_CHARS],
                        sim=round(h["similarity"], 3) if h.get("similarity") is not None else None))
        if len(out) == KEEP_NOTES:
            break
    return out, float(r.get("top_similarity") or 0)


# ---------------------------------------------------------------- conflicts
_DUR = r"(?:[<≤~]\s*)?\d+(?:\.\d+)?\s*[- ]?(?:seconds?|secs?|minutes?|mins?|hours?|hrs?|h|days?)\b"
_WATCH = [
    ("Recovery time (RTO)", {"RES-02"}, re.compile(r"\b(?:RTO|recovery time objective)\b[^.\n|;]{0,40}?(" + _DUR + ")", re.I)),
    ("Data loss allowed (RPO)", {"RES-02"}, re.compile(r"\b(?:RPO|recovery point objective)\b[^.\n|;]{0,40}?(" + _DUR + r"|near[- ]zero|zero|=\s*0\b)", re.I)),
    ("FINTRAC retention", {"CMP-04", "CMP-07"}, re.compile(r"FINTRAC[^\n|]{0,80}?\b((?:\d+|five|seven)[- ]years?)", re.I)),
]
_UNIT = [("second", 1), ("sec", 1), ("minute", 60), ("min", 60), ("hour", 3600), ("hr", 3600), ("h", 3600), ("day", 86400)]
_scan = {"mtime": None, "found": []}


def _norm(v: str) -> tuple[str, float]:
    """One spelling per value, so '4h', '~4 hours' and '< 4 hours' share a row. The excerpt shows the sign."""
    v = re.sub(r"\s+", " ", v.lower()).strip()
    if v.startswith("=") or v == "zero":
        return "zero", 0
    if "near" in v:
        return "near zero", 0.5
    m = re.match(r"([<≤~]?)\s*(\d+(?:\.\d+)?|five|seven)[- ]*([a-z]+)", v)
    if not m:
        return v, 9e9
    sign, num, unit = m.groups()
    num = {"five": 5, "seven": 7}.get(num) or float(num)
    if num == 0:
        return "zero", 0
    if unit.startswith("year"):
        return f"{num:g} years", num
    for u, s in _UNIT:
        if unit.startswith(u):
            if s in (1, 60) and num and num % 60 == 0:      # 60 minutes is 1 hour
                num, s = num / 60, s * 60
            full = {1: "second", 60: "minute", 3600: "hour", 86400: "day"}[s]
            return f"{num:g} {full}{'' if num == 1 else 's'}", num * s
    return v, 9e9


def _plain(x: str) -> str:
    """Note formatting removed, so an excerpt reads as a sentence."""
    x = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", x)
    x = re.sub(r"\[!\w+\][+-]?|`+|\*\*|__|^[\s>#*+-]+|[─━═►▶│┌└├]+", " ", x)
    x = re.sub(r"\s*\|\s*", ", ", x.strip().strip("|"))
    return re.sub(r"\s+", " ", x).strip(" ,")


def _excerpt(t: str, a: int, b: int) -> str:
    """The whole line holding the value, cut only between sentences or words."""
    start = t.rfind("\n", 0, a) + 1
    end = t.find("\n", b)
    end = len(t) if end < 0 else end
    if end - start > 260:
        cut = [m.end() for m in re.finditer(r"[.;!?]\s+", t[start:a])]
        if cut:
            start += cut[-1]
        if a - start > 140:
            start = t.find(" ", a - 140) + 1
        stop = re.search(r"[.;!?](?=\s)", t[b:end])
        if stop:
            end = b + stop.end()
        if end - b > 140:
            sp = t.rfind(" ", b, b + 140)
            end = sp if sp > b else b
    return _plain(t[start:end])


def live_conflicts(p, items) -> list:
    paths = {e["path"] for i in items for e in i["evidence"]}
    return find_conflicts({i["id"] for i in items}, paths) if paths else []


def find_conflicts(qids: set, evidence_paths: set) -> list:
    """Different values the notes give for the same thing. Reads chunks.jsonl once."""
    p = Path(config.CHUNKS_PATH)
    if not p.exists():
        return []
    mt = p.stat().st_mtime
    if _scan["mtime"] != mt:
        found = []
        with open(p, encoding="utf-8") as fh:
            for line in fh:
                if not line.strip():
                    continue
                c = json.loads(line)
                t = c.get("text") or ""
                if re.search(r"practice question|anki", (c.get("section") or "") + (c.get("note_title") or ""), re.I):
                    continue            # exam drills are not guidance
                for name, _, rx in _WATCH:
                    for m in rx.finditer(t):
                        val, size = _norm(m.group(1))
                        found.append((name, val, size, c.get("note_path", ""), c.get("note_title", ""),
                                      _excerpt(t, m.start(), m.end()), _plain(c.get("section") or "")))
        _scan.update(mtime=mt, found=found)
    out = []
    for name, need, _ in _WATCH:
        if not (need & qids):
            continue
        vals = {}
        rows = [f for f in _scan["found"] if f[0] == name]
        # Recovery targets differ by system, so compare only the notes this project
        # drew on. A legal minimum is one fact, so there every note counts.
        mine = [f for f in rows if f[3] in evidence_paths]
        if name != "FINTRAC retention" and len({f[1] for f in mine}) > 1:
            rows = mine
        for n, val, size, path, title, snip, sec in rows:
            v = vals.setdefault(val, dict(value=val, size=size, notes={}))
            v["notes"].setdefault(path, dict(path=path, title=title, section="" if sec == "(preamble)" else sec, text=snip, used=path in evidence_paths))
        if len(vals) > 1:
            rows = []
            for v in sorted(vals.values(), key=lambda x: x["size"]):
                notes = sorted(v["notes"].values(), key=lambda n: (not n["used"], n["path"]))
                rows.append(dict(value=v["value"], count=len(notes), notes=notes[:4]))
            out.append(dict(topic=name, values=rows))
    return out


def cautions_for(evidence: list) -> list:
    """Warnings for lines that still carry a known error. Corrected lines are skipped."""
    ok = catalogue()["corrected"]
    lines = [l for e in evidence for l in e["text"].split("\n") if not ok.search(l)]
    return [t for rx, t in catalogue()["cautions"] if any(rx.search(l) for l in lines)]


# ---------------------------------------------------------------- drafting
# The two prompts live in project_data/*.txt and are read on every call, so wording
# can be tuned without restarting the app.
FACT_AREAS = {"BIZ", "STK", "SCP", "CST", "ELC"}
FACT_FEEDS = {"brief", "scope", "stakeholder-map", "cost-model", "glossary"}


def needs_facts(q) -> bool:
    """True when only the project's own people can answer. Notes can guide, not answer."""
    return not q["added"] and (q["area"] in FACT_AREAS or q["feeds"] in FACT_FEEDS)


def prompt_for(q) -> str:
    return (DATA / ("prompt-facts.txt" if needs_facts(q) else "prompt-guidance.txt")).read_text(encoding="utf-8")


def build_prompt(project, batch):
    parts = [prompt_for(batch[0][0]), f"PROJECT: {project['name']}", f"ABOUT: {project['about'] or '(not described)'}", ""]
    for q, ev in batch:
        parts.append(f"=== QUESTION {q['id']} ===\n{q['question']}\nA complete answer holds: {q['holds']}")
        parts += [f"[{e['n']}] {e['title']}: {e['text']}" for e in ev]
        parts.append("")
    return "\n".join(parts)


class Paused(Exception):
    """Stops the run with a message the user can act on."""


_gate = threading.Lock()


def call_writer(prompt: str, writer: str) -> str:
    try:
        with httpx.Client() as c, _gate:
            if writer == "gemini":
                if not config.GEMINI_API_KEY:
                    raise Paused("No Gemini key is set. Switch the writer to This Mac.")
                send = lambda: c.post(
                    f"https://generativelanguage.googleapis.com/v1beta/models/{config.GEMINI_MODEL}:generateContent",
                    headers={"x-goog-api-key": config.GEMINI_API_KEY},
                    json={"contents": [{"parts": [{"text": prompt}]}],
                          "generationConfig": {"responseMimeType": "application/json",
                                               "maxOutputTokens": 24000, "temperature": 0.2,
                                               "thinkingConfig": {"thinkingBudget": 0}}},
                    timeout=300.0)
                r = send()
                for pause in (15, 45, 90):      # Google is briefly overloaded: wait and try again
                    if r.status_code not in (500, 502, 503, 504):
                        break
                    time.sleep(pause)
                    r = send()
                if r.status_code in (500, 502, 503, 504):
                    raise Paused("Gemini is overloaded right now. Everything so far is saved. Press Continue in a few minutes.")
                if r.status_code == 429:
                    raise Paused("Gemini's free limit is used up. Press Continue tomorrow, or switch the writer to This Mac.")
                r.raise_for_status()
                return r.json()["candidates"][0]["content"]["parts"][0]["text"]
            r = c.post(f"{config.OLLAMA_URL}/api/generate",
                       json={"model": config.GEN_MODEL, "prompt": prompt, "stream": False,
                             "format": "json", "think": False, "keep_alive": "30m",
                             "options": {"num_ctx": 8192, "num_predict": 2400, "temperature": 0.2}},
                       timeout=600.0)
            r.raise_for_status()
            return r.json()["response"]
    except httpx.ConnectError:
        raise Paused("Could not reach Gemini." if writer == "gemini" else
                     "Ollama is not running on the Mac. Open Ollama, then press Continue.")


_NAMES = re.compile(r"\[[^\]]*\]|\b(?:ISO(?:/IEC)?|PCI|NIST|SP|FIPS|Req(?:uirement)?|WCAG|TLS|AES|RSA|SHA|RFC|CSF|Basel|BCBS|Law|Article|Section|Part)[\s-]*\d[\w.:/-]*"
                    r"|\b[A-Za-z]+[-.]?\d[\w.-]*", re.I)     # citations and names such as E-21 or pacs.008


def _num(s):
    return {n.rstrip(".,") for n in re.findall(r"\d[\d.,]*", _NAMES.sub(" ", s))}


def parse_drafts(raw: str, batch) -> dict:
    try:
        data = json.loads(raw)
    except Exception:
        from generate import _extract_json
        data = _extract_json(raw)
    rows = data.get("answers", []) if isinstance(data, dict) else (data if isinstance(data, list) else [])
    want = {q["id"]: (q, ev) for q, ev in batch}
    out = {}
    for a in rows:
        if not isinstance(a, dict) or a.get("id") not in want:
            continue
        q, ev = want[a["id"]]
        d = {k: (a[k].strip() if isinstance(a.get(k), str) else "")
             for k in ("coverage", "answer", "requirement", "missing", "conflict")}
        d["coverage"] = d["coverage"].lower()
        if d["coverage"] not in ("full", "partial", "none"):
            d["coverage"] = "partial"
        if not d["answer"]:
            d["coverage"] = "none"
        if d["coverage"] == "none":
            d["answer"] = d["requirement"] = ""
        valid = {e["n"] for e in ev}
        d["cited"] = sorted({int(x) for g in re.findall(r"\[([\d\s,]+)\]", d["answer"])
                             for x in re.findall(r"\d+", g)} & valid)
        if needs_facts(q):
            d["requirement"] = d["conflict"] = ""
        if d["coverage"] == "full" and (needs_facts(q) or not d["cited"] or d["missing"]):
            d["coverage"] = "partial"                  # no source, or something still to decide, is not a full answer
        nums = _num(d["answer"] + " " + d["requirement"]) - _num(q["question"] + " " + q["holds"])
        notes = _num(" ".join(e["text"] + " " + e["title"] for e in ev))
        d["unsupported"], d["example"] = sorted(nums - notes), sorted(nums & notes)
        out[a["id"]] = d
    return out


# ---------------------------------------------------------------- the run
_jobs: dict[int, threading.Event] = {}      # project id -> stop signal
_joblock = threading.Lock()


def _state(pid, job, note=""):
    run("UPDATE projects SET job=?, job_note=?, updated=? WHERE id=?", (job, note, time.time(), pid))


def _safe(e):
    from generate import _safe_err
    return _safe_err(e)[:300]


def _work(pid: int, stop: threading.Event):
    try:
        p = get_project(pid)
        qs = select(p["keys"], bool(p["additions"]))
        have = {r["qid"]: r for r in run("SELECT * FROM items WHERE project=?", (pid,))}
        # Look again when nothing was found yet, or the notes changed since and no draft exists.
        notes_at = Path(config.CHUNKS_PATH).stat().st_mtime if Path(config.CHUNKS_PATH).exists() else 0
        todo = [q for q in qs if not (h := have.get(q["id"], {})).get("evidence")
                or (not h["draft"] and not h["mine"] and not h["na"] and (h["updated"] or 0) < notes_at)]
        for i, q in enumerate(todo, 1):
            if stop.is_set():
                return _state(pid, "paused", "Stopped. Press Continue to carry on.")
            _state(pid, "finding", f"Finding notes: {i} of {len(todo)}")
            ev, top = find_notes(q, p)
            run("""INSERT INTO items(project,qid,evidence,top,updated) VALUES(?,?,?,?,?)
                   ON CONFLICT(project,qid) DO UPDATE SET evidence=excluded.evidence, top=excluded.top""",
                (pid, q["id"], json.dumps(ev), top, time.time()))
        have = {r["qid"]: r for r in run("SELECT * FROM items WHERE project=?", (pid,))}
        ids = {q["id"] for q in qs}
        paths = {e["path"] for k, r in have.items() if k in ids for e in json.loads(r["evidence"] or "[]")}
        _state(pid, "finding", "Comparing values across your notes")
        run("UPDATE projects SET conflicts=? WHERE id=?", (json.dumps(find_conflicts(ids, paths)), pid))

        wait = [(q, json.loads(have[q["id"]]["evidence"])) for q in qs
                if not have[q["id"]]["draft"] and not have[q["id"]]["na"] and not have[q["id"]]["mine"]]
        done, total = 0, len(wait)
        size = CLOUD_BATCH if p["writer"] == "gemini" else LOCAL_BATCH
        # Every call uses one prompt, so the two kinds are never mixed in a batch.
        kinds = [[b for b in wait if needs_facts(b[0]) == k] for k in (False, True)]
        for batch in (g[i:i + size] for g in kinds for i in range(0, len(g), size)):
            got, err = {}, ""
            _state(pid, "drafting", f"Drafting answers: {done} of {total}")
            live = [(q, ev) for q, ev in batch if ev]
            for q, ev in batch:
                if not ev:
                    got[q["id"]] = dict(coverage="none", answer="", requirement="", missing="", conflict="",
                                        unsupported=[], example=[], cited=[])
            for attempt in range(2):      # second pass asks only for what was missed
                left = [b for b in live if b[0]["id"] not in got]
                if not left:
                    break
                if stop.is_set():
                    return _state(pid, "paused", "Stopped. Press Continue to carry on.")
                try:
                    got.update(parse_drafts(call_writer(build_prompt(p, left), p["writer"]), left))
                except Paused as e:
                    return _state(pid, "paused", str(e))
                except Exception as e:
                    err = _safe(e)
            for q, _ in batch:
                d = got.get(q["id"])
                run("UPDATE items SET draft=?, draft_by=?, error=?, updated=? WHERE project=? AND qid=?",
                    (json.dumps(d) if d else None, p["writer"] if d else None,
                     "" if d else (err or "The writer skipped this question"), time.time(), pid, q["id"]))
            done += len(batch)
        failed = run("SELECT COUNT(*) n FROM items WHERE project=? AND error<>''", (pid,), one=True)["n"]
        _state(pid, "done", f"{failed} could not be drafted. Press Continue to retry them." if failed else "")
    except Exception as e:
        _state(pid, "paused", f"Stopped by an error: {_safe(e)}")
    finally:
        with _joblock:
            _jobs.pop(pid, None)


def start(pid: int):
    with _joblock:
        if pid in _jobs:
            return
        if _jobs:
            other = run("SELECT name FROM projects WHERE id=?", (next(iter(_jobs)),), one=True)
            raise HTTPException(409, f"\"{other['name'] if other else 'Another project'}\" is still running. "
                                     "Only one project runs at a time. Open it and press Stop, or wait for it to finish.")
        ev = _jobs[pid] = threading.Event()
    _state(pid, "finding", "Starting")
    threading.Thread(target=_work, args=(pid, ev), daemon=True).start()


# ---------------------------------------------------------------- shaping
def items_for(p) -> list:
    rows = {r["qid"]: r for r in run("SELECT * FROM items WHERE project=?", (p["id"],))}
    out = []
    for q in select(p["keys"], bool(p["additions"])):
        r = rows.get(q["id"], {})
        ev = json.loads(r.get("evidence") or "[]")
        d = json.loads(r["draft"]) if r.get("draft") else None
        if r.get("na"):
            st = "na"
        elif (r.get("mine") or "").strip():
            st = "mine"
        elif d is None:
            st = "waiting"
        elif needs_facts(q):
            st = "facts"
        else:
            st = {"full": "partial" if d["missing"] else "drafted", "partial": "partial", "none": "open"}[d["coverage"]]
        out.append({**q, "section": SECTION_OF.get(q["feeds"], "context"), "status": st, "fact": needs_facts(q), "evidence": ev,
                    "draft": d, "mine": r.get("mine") or "", "na": bool(r.get("na")),
                    "error": r.get("error") or "", "cautions": cautions_for(ev + ([{"text": d["answer"]}] if d else [])),
                    "weak": bool(ev) and (r.get("top") or 0) < WEAK_SIM})
    return out


def tally(items):
    t = dict(total=len(items), mine=0, drafted=0, partial=0, facts=0, open=0, waiting=0, na=0)
    for i in items:
        t[i["status"]] += 1
    return t


# ---------------------------------------------------------------- API
class NewProject(BaseModel):
    name: str = Field(min_length=1, max_length=160)
    about: str = Field("", max_length=4000)
    keys: list[str] = []
    additions: bool = True
    writer: str = "ollama"


class Mine(BaseModel):
    mine: str | None = Field(None, max_length=20000)
    na: bool | None = None


def _clean(b: NewProject):
    if not b.name.strip():
        raise HTTPException(422, "Give the project a name")
    if b.writer not in ("ollama", "gemini"):
        raise HTTPException(422, "Unknown writer")
    known = catalogue()["keys"]
    return b.name.strip(), b.about.strip(), json.dumps([k for k in known if k in b.keys and k != "always"])


@router.get("/project")
def page():
    return FileResponse(str(PAGE), headers={"Cache-Control": "no-cache"})


@router.get("/api/project/catalogue")
def api_catalogue():
    c, counts = catalogue(), {}
    add = {}
    for q in c["questions"]:
        t = add if q["added"] else counts
        t[q["applies"]] = t.get(q["applies"], 0) + 1
    return dict(keys=c["keys"], counts=counts, add_counts=add, areas=c["areas"],
                sections={k: v[0] for k, v in FEEDS.items()}, total=sum(counts.values()),
                local_model=config.GEN_MODEL, cloud_model=config.GEMINI_MODEL, cloud=bool(config.GEMINI_API_KEY))


@router.get("/api/project/list")
def api_list():
    out = []
    for r in run("SELECT id FROM projects ORDER BY updated DESC"):
        p = get_project(r["id"])
        out.append(dict(id=p["id"], name=p["name"], about=p["about"], updated=p["updated"],
                        job=p["job"], tally=tally(items_for(p))))
    return out


@router.post("/api/project")
def api_new(b: NewProject):
    name, about, keys = _clean(b)
    now = time.time()
    pid = run("INSERT INTO projects(name,about,keys,additions,writer,created,updated) VALUES(?,?,?,?,?,?,?)",
              (name, about, keys, int(b.additions), b.writer, now, now))
    return {"id": pid}


@router.get("/api/project/{pid}")
def api_get(pid: int):
    p = get_project(pid)
    its = items_for(p)
    p["conflicts"] = live_conflicts(p, its)
    return dict(project=p, items=its, tally=tally(its))


@router.get("/api/project/{pid}/progress")
def api_progress(pid: int):
    p = get_project(pid)
    return dict(job=p["job"], note=p["job_note"], tally=tally(items_for(p)))


@router.put("/api/project/{pid}")
def api_edit(pid: int, b: NewProject):
    old = get_project(pid)
    if pid in _jobs:
        raise HTTPException(409, "Stop the run before changing the settings")
    name, about, keys = _clean(b)
    run("UPDATE projects SET name=?,about=?,keys=?,additions=?,writer=?,updated=? WHERE id=?",
        (name, about, keys, int(b.additions), b.writer, time.time(), pid))
    if (name, about) != (old["name"], old["about"]):     # drafts were written for the old wording
        run("UPDATE items SET evidence=NULL, draft=NULL, error='' WHERE project=?", (pid,))
    return {"ok": True}


@router.delete("/api/project/{pid}")
def api_delete(pid: int):
    get_project(pid)
    if pid in _jobs:
        raise HTTPException(409, "Stop the run before deleting the project")
    run("DELETE FROM items WHERE project=?", (pid,))
    run("DELETE FROM projects WHERE id=?", (pid,))
    return {"ok": True}


@router.post("/api/project/{pid}/run")
def api_run(pid: int):
    get_project(pid)
    start(pid)
    return {"ok": True}


@router.post("/api/project/{pid}/stop")
def api_stop(pid: int):
    if pid in _jobs:
        _jobs[pid].set()
        _state(pid, get_project(pid)["job"], "Stopping after the current step")
    return {"ok": True}


@router.post("/api/project/{pid}/redraft")
def api_redraft_all(pid: int, ids: str = ""):
    """Write every draft again, or only the listed ids. Your own answers are left alone."""
    get_project(pid)
    if pid in _jobs:
        raise HTTPException(409, "Stop the run first")
    pick = [i for i in ids.split(",") if i in catalogue()["by_id"]]
    if ids and not pick:
        raise HTTPException(422, "None of those question ids exist")
    more = f" AND qid IN ({','.join('?' * len(pick))})" if pick else ""
    run("UPDATE items SET draft=NULL, error='' WHERE project=?" + more, (pid, *pick))
    start(pid)
    return {"ok": True}


@router.post("/api/project/{pid}/item/{qid}/redraft")
def api_redraft(pid: int, qid: str):
    p, q = get_project(pid), catalogue()["by_id"].get(qid)
    if not q:
        raise HTTPException(404, "No such question")
    try:
        ev, top = find_notes(q, p)
        d = None if ev else dict(coverage="none", answer="", requirement="", missing="", conflict="",
                                 unsupported=[], example=[], cited=[])
        for _ in range(2):            # one retry if the reply cannot be read
            d = d or parse_drafts(call_writer(build_prompt(p, [(q, ev)]), p["writer"]), [(q, ev)]).get(qid)
    except Paused as e:
        raise HTTPException(503, str(e))
    except Exception as e:
        raise HTTPException(502, _safe(e))
    if not d:
        raise HTTPException(502, "The writer's reply could not be read. Try again.")
    run("INSERT OR IGNORE INTO items(project,qid) VALUES(?,?)", (pid, qid))
    run("UPDATE items SET evidence=?, top=?, draft=?, draft_by=?, error='', updated=? WHERE project=? AND qid=?",
        (json.dumps(ev), top, json.dumps(d), p["writer"], time.time(), pid, qid))
    return next((i for i in items_for(p) if i["id"] == qid), {})


@router.put("/api/project/{pid}/item/{qid}")
def api_item(pid: int, qid: str, b: Mine):
    get_project(pid)
    if qid not in catalogue()["by_id"]:
        raise HTTPException(404, "No such question")
    run("INSERT OR IGNORE INTO items(project,qid) VALUES(?,?)", (pid, qid))
    if b.mine is not None:
        run("UPDATE items SET mine=?, updated=? WHERE project=? AND qid=?", (b.mine.strip(), time.time(), pid, qid))
    if b.na is not None:
        run("UPDATE items SET na=?, updated=? WHERE project=? AND qid=?", (int(b.na), time.time(), pid, qid))
    return next((i for i in items_for(get_project(pid)) if i["id"] == qid), {})


# ---------------------------------------------------------------- export
LABEL = dict(mine="Your answer", drafted="Draft from notes", partial="Partial draft from notes",
             facts="Needs your facts", open="Open", waiting="Not run yet", na="Not applicable")


def document(p) -> list:
    """The project as (style, text) blocks. Word and Markdown both render this."""
    its = items_for(p)
    p["conflicts"] = live_conflicts(p, its)
    t, keys = tally(its), catalogue()["keys"]
    live = [i for i in its if i["status"] != "na"]
    B = [("title", p["name"]), ("p", f"Requirements and design working document. Exported {time.strftime('%d %B %Y')}.")]
    if p["about"]:
        B.append(("p", p["about"]))
    B += [("h1", "Where this stands"),
          ("p", f"{t['total']} questions apply. {t['mine']} have your own answer, {t['drafted']} are drafted from notes, "
                f"{t['partial']} are partly drafted, {t['facts']} need facts from your project team, {t['open'] + t['waiting']} are open and {t['na']} are marked not applicable."),
          ("p", "Drafts come from general notes, not from facts about this project. Confirm each one before relying on it."),
          ("p", "Scope ticks: " + (", ".join(keys[k] for k in p["keys"]) or "none beyond the questions every project gets") + ".")]
    if p["conflicts"]:
        B.append(("h1", "Values that differ across the notes"))
        B.append(("p", "These may describe different systems or be a real contradiction. Set one value for this project."))
        for c in p["conflicts"]:
            B.append(("h2", c["topic"]))
            for v in c["values"]:
                more = f" and {v['count'] - 2} more" if v["count"] > 2 else ""
                B.append(("li", f"{v['value']}: " + "; ".join(f"{n['title']} (\"{n['text']}\")" for n in v["notes"][:2]) + more))
    reqs = [i for i in live if i["draft"] and i["draft"]["requirement"] and i["status"] in ("drafted", "partial")]
    if reqs:
        B.append(("h1", "Draft requirement statements"))
        for i in reqs:
            B.append(("li", f"REQ-{i['id']}: {i['draft']['requirement']}"))
    for sec, (head, _) in FEEDS.items():
        rows = [i for i in live if i["section"] == sec and i["status"] in ("mine", "drafted", "partial")]
        if not rows:
            continue
        B.append(("h1", head))
        for i in rows:
            B.append(("h2", f"{i['id']}  {i['question']}"))
            B.append(("b", LABEL[i["status"]]))
            d = i["draft"]
            if i["status"] == "mine":
                B += [("p", x) for x in i["mine"].splitlines() if x.strip()]
                continue
            B.append(("p", d["answer"]))
            if d["missing"]:
                B.append(("p", "Still to confirm: " + d["missing"]))
            if d["conflict"]:
                B.append(("p", "Notes disagree: " + d["conflict"]))
            if d["unsupported"]:
                B.append(("p", "Check these numbers, they are not in the notes: " + ", ".join(d["unsupported"])))
            if d.get("example"):
                B.append(("p", "Numbers taken from a note, confirm they apply here: " + ", ".join(d["example"])))
            if not d["cited"]:
                B.append(("p", "The draft cites no source. Check it against the notes listed."))
            B += [("p", "Caution: " + c) for c in i["cautions"]]
            src = [e for e in i["evidence"] if e["n"] in d["cited"]] or i["evidence"]
            B.append(("src", "Sources: " + "; ".join(f"[{e['n']}] {e['title']} ({e['vault']})" for e in src)))
    fct = [i for i in live if i["status"] == "facts"]
    if fct:
        B.append(("h1", "Facts to collect from the project team"))
        for i in fct:
            d = i["draft"]
            B += [("h2", f"{i['id']}  {i['question']}"), ("p", "A complete answer holds: " + i["holds"] + ".")]
            if d["answer"]:
                B.append(("p", d["answer"]))
            if d["missing"]:
                B.append(("p", "Ask: " + d["missing"]))
            src = [e for e in i["evidence"] if e["n"] in d["cited"]]
            if src:
                B.append(("src", "Sources: " + "; ".join(f"[{e['n']}] {e['title']} ({e['vault']})" for e in src)))
    opn = [i for i in live if i["status"] in ("open", "waiting")]
    if opn:
        B.append(("h1", "Open questions"))
        for i in opn:
            ask = i["draft"]["missing"] if i["draft"] else ""
            B.append(("li", f"{i['id']}: {i['question']} A complete answer holds: {i['holds']}." + (f" {ask}" if ask else "")))
    na = [i for i in its if i["status"] == "na"]
    if na:
        B.append(("h1", "Marked not applicable"))
        B += [("li", f"{i['id']}: {i['question']}" + (f" Reason: {i['mine']}" if i["mine"] else "")) for i in na]
    return B


def to_md(B):
    pre = dict(title="# ", h1="\n## ", h2="\n### ", li="- ", p="", b="", src="")
    out = []
    for s, x in B:
        x = x.replace("\n", " ")
        out.append(f"**{x}**\n" if s == "b" else f"*{x}*\n" if s == "src" else
                   pre[s] + x + ("" if s == "li" else "\n"))
    return "\n".join(out)


def to_docx(B) -> bytes:
    st = dict(title="Title", h1="Heading1", h2="Heading2", li="ListBullet", p="Normal", b="Label", src="Sources")
    clean = lambda x: escape(re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", x))
    body = "".join(f'<w:p><w:pPr><w:pStyle w:val="{st[s]}"/></w:pPr><w:r><w:t xml:space="preserve">{clean(x)}</w:t></w:r></w:p>'
                   for s, x in B)
    W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
    H = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'

    def style(i, n, rpr, ppr="", based=True):
        return (f'<w:style w:type="paragraph" {"w:default=" + chr(34) + "1" + chr(34) if i == "Normal" else ""} w:styleId="{i}"><w:name w:val="{n}"/>'
                + ('<w:basedOn w:val="Normal"/>' if based else "") + f"<w:qFormat/><w:pPr>{ppr}</w:pPr><w:rPr>{rpr}</w:rPr></w:style>")
    sp = lambda a, b: f'<w:spacing w:before="{a}" w:after="{b}"/>'
    styles = (f"{H}<w:styles {W}>"
              + style("Normal", "Normal", '<w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:cs="Calibri"/><w:sz w:val="22"/>', '<w:spacing w:after="120" w:line="264" w:lineRule="auto"/>', False)
              + style("Title", "Title", '<w:b/><w:sz w:val="44"/>', sp(0, 160))
              + style("Heading1", "heading 1", '<w:b/><w:color w:val="1F3864"/><w:sz w:val="32"/>', "<w:keepNext/>" + sp(360, 120) + '<w:outlineLvl w:val="0"/>')
              + style("Heading2", "heading 2", '<w:b/><w:sz w:val="24"/>', "<w:keepNext/>" + sp(240, 60) + '<w:outlineLvl w:val="1"/>')
              + style("ListBullet", "List Bullet", "", '<w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr>' + sp(0, 80))
              + style("Label", "Label", '<w:b/><w:color w:val="595959"/><w:sz w:val="20"/>', "<w:keepNext/>" + sp(0, 40))
              + style("Sources", "Sources", '<w:color w:val="595959"/><w:sz w:val="20"/>') + "</w:styles>")
    num = (f'{H}<w:numbering {W}><w:abstractNum w:abstractNumId="0"><w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="bullet"/>'
           '<w:lvlText w:val="•"/><w:lvlJc w:val="left"/><w:pPr><w:ind w:left="500" w:hanging="300"/></w:pPr></w:lvl></w:abstractNum>'
           '<w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num></w:numbering>')
    ct = "application/vnd.openxmlformats-officedocument.wordprocessingml."
    rt = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/"
    rel = '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", f'{H}<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                   '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>'
                   + "".join(f'<Override PartName="/word/{f}.xml" ContentType="{ct}{k}+xml"/>' for f, k in
                             (("document", "document.main"), ("styles", "styles"), ("numbering", "numbering"))) + "</Types>")
        z.writestr("_rels/.rels", f'{H}{rel}<Relationship Id="rId1" Type="{rt}officeDocument" Target="word/document.xml"/></Relationships>')
        z.writestr("word/_rels/document.xml.rels", f'{H}{rel}<Relationship Id="rId1" Type="{rt}styles" Target="styles.xml"/>'
                   f'<Relationship Id="rId2" Type="{rt}numbering" Target="numbering.xml"/></Relationships>')
        z.writestr("word/document.xml", f'{H}<w:document {W}><w:body>{body}<w:sectPr><w:pgSz w:w="12240" w:h="15840"/>'
                   '<w:pgMar w:top="1300" w:right="1300" w:bottom="1300" w:left="1300" w:header="700" w:footer="700" w:gutter="0"/></w:sectPr></w:body></w:document>')
        z.writestr("word/styles.xml", styles)
        z.writestr("word/numbering.xml", num)
    return buf.getvalue()


@router.get("/api/project/{pid}/export.{kind}")
def api_export(pid: int, kind: str):
    p = get_project(pid)
    if kind not in ("docx", "md"):
        raise HTTPException(404, "Export as docx or md")
    B = document(p)
    slug = re.sub(r"[^A-Za-z0-9]+", "-", p["name"]).strip("-")[:60] or "project"
    data, mt = (to_docx(B), "application/vnd.openxmlformats-officedocument.wordprocessingml.document") if kind == "docx" \
        else (to_md(B).encode(), "text/markdown; charset=utf-8")
    return Response(data, media_type=mt, headers={"Content-Disposition": f'attachment; filename="{slug}.{kind}"'})


# A run cannot survive a restart, so anything marked running is really paused.
try:
    run("UPDATE projects SET job='paused', job_note='The app restarted. Press Continue to carry on.' WHERE job IN ('finding','drafting')")
except Exception as _e:
    print(f"[project] WARN: {_e}")

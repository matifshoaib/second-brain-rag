# Second Brain guide

Read this when you have forgotten how it all works. For pictures, open [second-brain-overview.pptx](second-brain-overview.pptx).

## Three tools

| Tool | Address | Use it to |
|---|---|---|
| **Ask** | `http://localhost:8000` | Look something up in your notes |
| **Project** | `http://localhost:8000/project` | Prepare requirements and design for a piece of work |
| **Drill** | `http://localhost:8010` | Learn and revise your notes |

Ask and Project are one app. The Drill is a separate app at a separate address, so its Progress panel and Rescan button never appear in Ask.

## Ask

1. Type a question and press Enter. A broad one can take a minute or more, because the default model runs on the Mac.
2. Read the answer, then the source cards that name the notes it used.
3. Read the gaps. They list what the notes do not cover.
4. To search one subject only, change **All vaults** at the top. To use Gemini for one question, change the menu beside it.

## Project

1. Click **Project**, then **New project**. Give it a name and one or two sentences. Leave out anything your employer treats as confidential.
2. Check the ticks. They decide which catalogue questions apply.
3. Choose who writes the drafts. Gemini writes better. This Mac is private but misreads notes more often.
4. Press **Start**. It runs in the background. **Stop** and **Continue** work at any time, and nothing is lost.
5. Open a topic, then a question. Type under **Your answer** and press **Save answer** to replace the draft.
6. Press **Download Word** or **Download Markdown**.

| Label | Meaning |
|---|---|
| Your answer | You have written or approved it |
| Drafted from notes | A full draft exists. Check it before you rely on it |
| Partly drafted | The notes cover some of it, or something is still to be decided |
| Needs your facts | Only the project team knows. Use these as meeting questions |
| Open | The notes say nothing useful about it |
| Not run yet | Press Continue |

Warnings on a question:

| Warning | Meaning |
|---|---|
| Check these numbers | The figure is not in that question's notes. Do not use it until you confirm it |
| Numbers taken from a note | The figure comes from an example. Confirm that it applies |
| No source cited | Check the draft against the notes listed under it |
| Caution on a source note | The note, or the draft, carries a known regulatory error |

**Values to settle**, at the bottom of a project, lists recovery times, data-loss limits and FINTRAC retention periods that differ across the notes. Pick one value for the project.

Only one project runs at a time.

## Drill

1. Open `http://localhost:8010` and answer the card in your own words. Press **Check answer**.
2. It marks the answer against the note and decides when to show it again.
3. Click the bar chart icon at the top right for **Progress**. **Rescan** is at the bottom of that panel. Press it after notes change.

More detail: [quiz/README.md](../quiz/README.md).

## After notes change

Run all of this from the repository folder. Edit the source vault only, never the stamped copy.

```bash
cd ~/brain/second-brain-rag

# 1. add the practice blocks and cut the notes into passages
.venv/bin/python3 stamp_apply.py --vault ~/brain/source-vault --out ~/brain/stamped --blocks-dir batches
CORPUS_DIR=~/brain/stamped OUT_DIR=~/brain/second-brain-rag .venv/bin/python3 chunker_v2.py

# 2. refresh the search index and restart Ask and Project
.venv/bin/python3 prune_index.py && caffeinate -i .venv/bin/python3 embed_repair.py \
  && launchctl kickstart -k gui/$(id -u)/com.secondbrain.rag

# 3. check that search quality has not dropped (76% Top-1, 86% Top-K)
.venv/bin/python3 eval_retrieval.py --md retrieval-eval-report.md 2>&1 | grep -E "Top-1|Top-K"
```

Then press **Rescan** in the Drill.

A new note needs a practice block in `batches/` before step 1. If you store notes in two places, change both.

## When something looks wrong

| What you see | What to do |
|---|---|
| The page will not open | Wake the Mac, then run the restart command below |
| Three dots for minutes | The Mac model is still writing. Wait up to five minutes, then refresh |
| "Gemini's free limit is used up" | Press Continue the next day |
| "Gemini is overloaded" | Press Continue in a few minutes |
| "... is still running" | Another project is running. Open it and press Stop, or wait |
| "Ollama is not running" | Open the Ollama app, then press Continue |
| No Progress or Rescan | You are in Ask. Go to `localhost:8010` |

```bash
launchctl kickstart -k gui/$(id -u)/com.secondbrain.rag      # restart Ask and Project
launchctl kickstart -k gui/$(id -u)/com.secondbrain.drill    # restart the Drill
```

## What is where

| Place | Holds | In Git? |
|---|---|---|
| `~/brain/source-vault` | The notes. Edit these | No |
| `~/brain/stamped` | Working copy with practice blocks. Rebuilt every time | No |
| `~/brain/chroma` | The search index | No |
| `~/brain/second-brain-rag` | The code | Yes |
| `batches/` | Practice blocks for every note | No |
| `chunks.jsonl` | The passages, with employer names removed | No |
| `projects/projects.db` | Saved projects and answers | No |
| `quiz/quiz.db` | Drill schedule and scores | No |
| `.env` | Settings and the Gemini key | No |
| `redact.py` | The list of names to remove | No |

Git does not back up anything marked No. Copy those folders somewhere safe yourself.

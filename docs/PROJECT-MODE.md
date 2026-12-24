# Project tab: how it works

Name a project, tick what applies, and every matching question from a 392-question catalogue is looked up in the notes, drafted with sources, checked and saved.

It is separate from Ask by design. It has its own page and its own database, it only reads the notes index, and it can be removed by deleting the marked lines in `app.py` and `ui/index.html`.

## Files

| File | Role |
|---|---|
| `project_mode.py` | Everything on the server: catalogue, note lookup, drafting, checks, export, API |
| `ui/project.html` | The page |
| `project_data/question-catalogue.md` | 392 questions in 48 areas, kept exactly as supplied |
| `project_data/additions.json` | 7 extra questions, the known-error warnings, and pairs of overlapping questions |
| `project_data/prompt-guidance.txt` | Instructions for questions that the notes can answer |
| `project_data/prompt-facts.txt` | Instructions for questions that only the project team can answer |
| `projects/projects.db` | Saved projects (created on first use, never in Git) |
| `tests/test_project_mode.py` | Tests that need no model, index or notes |

## From tick to draft

1. **Select.** Every catalogue question has an *Applies* key such as `data` or `payments`. A project gets all `always` questions plus those for its ticks. A payment status database with data, payments, personal information and a regulated institution gets 259.
2. **Find notes.** The question, what a complete answer holds, and the project name go through the same retrieval that Ask uses. Up to four passages from four different notes are kept.
3. **Compare values.** All passages are scanned for recovery times, data-loss limits and FINTRAC retention. Different spellings of one value share a row. For recovery times and data-loss limits, only notes that this project drew on are compared, if they give at least two values.
4. **Draft.** Gemini gets up to 30 questions in one request, because its free tier limits requests per day. The local model gets one at a time.
5. **Check.** See below.
6. **Save.** Each batch is saved as it finishes, so a stop, restart or daily limit loses nothing.

If the notes changed after the lookup and a question has no draft yet, its notes are looked up again.

## Checks done in code

The model's own opinion of its draft is not trusted.

| Check | Effect |
|---|---|
| Project facts | Questions in the business, stakeholder, scope, cost and elicitation areas, and those feeding a brief, scope, stakeholder map, cost model or glossary, never receive a finished answer or a requirement. They become "Needs your facts" |
| Unsupported numbers | Any number in a draft that is not in that question's passages is listed under "Check these numbers". Standard names such as ISO 20022 are ignored |
| Example numbers | A number that is in a passage is listed for confirmation |
| Citations | Only citations to real passages count. A draft with none is never "full" |
| Still to confirm | A draft with something left to decide is never "full" |
| Known errors | Drafts and passages are matched against the warnings in `additions.json`. Lines already corrected are skipped |

## Why the checks exist

The first run used the local model, `qwen3:8b`. It treated worked examples in the notes as facts about the project: the database "makes money through interchange income", with an invented target date. Splitting off the facts questions stopped that on the questions that were retested.

Three rounds of instructions did not make it read reliably. It chose one recovery time when the notes gave several, misread a table of isolation levels, and picked a vendor product because one note used it. Gemini handled the same recovery-time question correctly and is the better writer here. The local model stays available for work that must not leave the Mac.

Gemini has its own fault: in a batch, it sometimes borrows a figure from another question's passages. 13 of the first 304 drafts did. The unsupported-number check caught those 13. It cannot catch borrowed wording that has no number in it.

## Changing things without a restart

The two prompt files are read on every call, and `ui/project.html` on every page load. Changes to `project_mode.py`, the catalogue or `additions.json` need a restart.

To add a question, edit `additions.json` and leave the catalogue as supplied. Every *Feeds* value must exist in `FEEDS` in `project_mode.py`, or the test fails.

## API

| Method and path | Does |
|---|---|
| `GET /api/project/catalogue` | Tick options, question counts, areas |
| `GET /api/project/list` | All projects with progress |
| `POST /api/project` | Create |
| `GET`, `PUT`, `DELETE /api/project/{id}` | Read, change settings, delete |
| `GET /api/project/{id}/progress` | Job state and counts |
| `POST /api/project/{id}/run` | Start or continue |
| `POST /api/project/{id}/stop` | Stop after the current step |
| `POST /api/project/{id}/redraft` | Redraft everything, or `?ids=RES-02,DBX-01` |
| `PUT /api/project/{id}/item/{question}` | Save your answer, or mark not applicable |
| `POST /api/project/{id}/item/{question}/redraft` | Redraft one question |
| `GET /api/project/{id}/export.docx` or `.md` | Download the document |

Changing a project's name or description clears its drafts, because they were written for the old wording. Your own answers are always kept.

## Privacy

With **This Mac**, nothing leaves the machine. With **Gemini**, the project name, the description and the note passages go to Google. Your own answers are never sent. Employer and system names are removed from passages before indexing, but not from what you type.

## Limits

- Drafts come from general notes. They are a starting point, not facts about the project.
- 35 catalogue questions cite only a walkthrough, not a published standard. The other citations have not been checked against the standards.
- You cannot yet add your own files to a project.

# What was built, and when

## 24 December 2026: Project tab

- **Added** the Project tab. See [PROJECT-MODE.md](PROJECT-MODE.md).
- **Added** an Ask and Project switch. The Ask header now fits a phone screen.
- **Fixed** the index refresh. A passage's id covers only its first 80 characters, so an edit further down kept the same id and the old wording stayed in search. `prune_index.py` now compares the text as well. The first run replaced 178 edited passages, 44 of them left over from earlier edits.
- **Corrected** 135 statements in 72 notes:
  - FINTRAC's minimum retention is five years, not seven. Seven is a policy choice.
  - OSFI E-21 and B-13 set no recovery times. The institution sets its own.
  - The 24-hour incident report comes from OSFI's incident reporting advisory, not B-13.
  - OSFI B-10 is the third-party risk guideline, not an operational risk one.
- **Added** this folder: a guide, a design note, this log and a presentation.
- Search quality held at 76% Top-1 and 86% Top-K. 1,579 notes, 46,913 passages.

Known and not yet fixed: a few notes say "OSFI requires 7 years" without naming a guideline, and some cite B-13 section numbers that do not match its three domains.

## November 2026: Drill, privacy and study depth

- **Added** the Drill: spaced repetition over every note, with scores computed in code.
- **Added** name removal before indexing, so employer and system names never reach the index, answers or the Drill.
- **Added** `prune_index.py` for renamed and deleted notes.
- **Added** study notes for AML, sanctions, PCI DSS, ISO/IEC 42001, quantum-safe migration, TOGAF and CISA.
- Moved the optional cloud model to Gemini 3.6 Flash.
- Grew from 1,507 notes on 15 November to 1,579.

## August 2026: search quality

- **Found** that exact-word search had never been running, because `rank_bm25` was not installed. Installing it raised Top-1 from 67% to 76%.
- **Added** a second search lane for practice blocks, a check on numbers in answers, and confidence based on the search score.
- **Repaired** 120 weak design blocks.
- **Rejected** two extra practice fields after testing. They did not help.
- **Removed** API keys from error messages shown on the page.

## June 2026: the first system

- Practice blocks written for every note: what to elicit, specify and design, and the regulatory hook.
- Local search and answers over 981 notes, then 1,328.
- A fixed set of 21 test questions, so that quality is measured.

The full story of the first system is in [the design book](../SECOND-BRAIN-DESIGN-BOOK-v3.md).

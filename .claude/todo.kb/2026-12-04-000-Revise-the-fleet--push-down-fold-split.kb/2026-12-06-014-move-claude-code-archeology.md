---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - CLAUDE.md
  - 2026-12-06-004-measure-claude-code-archeology.md
  - ../../../claude-code-archeology/SKILL.md
---

# `claude-code-archeology`: move what a minority of its loads use

**Parent:** <https:../2026-12-04-000-Revise-the-fleet--push-down-fold-split.md> (wave 2)

## Problem Statement

Do the move unit in `CLAUDE.md` for `claude-code-archeology`:

- "What it cost": the token tools (121 words, 2 of 19 loads) -> `when/asked-what-claude-code-work-cost.md`. The paragraph beginning "Library behind them" stays in the body, since every job uses it; move it under "The tools" so it no longer sits in a section about cost.
- "Recovery after a crash or freeze": the numbered steps (196 words, 8 of 50) -> `after/a-crash-or-freeze-killed-claude-code-sessions.md`. The opening lines naming `bin/dead-sessions` and the registry stay.
- "Rewinding to a state the picker will not offer" (353 words, 6 of 50) -> `when/returning-a-session-to-a-state-the-rewind-picker-will-not-offer.md`. "The file is a forest" stays in Format facts: it is how the occasion is recognized. Keep one line saying an abandoned branch can be extracted and resumed.
- "Mining a session for evidence": its first paragraph, on filing into an investigation (about 40 words, 0 loads) -> `when/a-transcript-is-evidence-in-an-incident.md`. The two habits stay.
- The skill has no bank: create `skill.kb/must-read.kb/`, with the stanza.

Not in this unit: the opening rule against grepping raw JSONL, the tools table, Format facts, and the description (propose a wording for the cost occasion in your report; do not edit it).

**Scope (only these files):** this file; `claude-code-archeology/`.

## Steps

- [x] Create bank and stanza
- [x] Four moves; library paragraph relocated under The tools
- [x] grep references; validate

## Decisions

- Cost entry in `when/` (asked what work cost); kept the [!DRAFT] marker with the moved text. Body keeps one line: "The `claude-tokens*` tools answer what a session or task cost."
- Recovery steps in `after/` (a crash already happened); heading and opening paragraph stay.
- Rewinding: heading stays with one line (abandoned branch can be extracted and resumed); the section moved verbatim.
- Mining: heading and two habits stay; paragraph moved with its `Skill(incident-forensics)` pointer.

## Open Questions

- `.claude/todo.md:127` cites the "Recovery after a crash" section (outside scope); its heading still exists, so it is still valid.

## Final report

`wc -w SKILL.md`: 1560 -> 950 (stanza and pointer lines included).

- What it cost (tokens paragraphs) -> `when/asked-what-claude-code-work-cost.md`, 133 words file (121 moved)
- Recovery numbered steps -> `after/a-crash-or-freeze-killed-claude-code-sessions.md`, 218 file (196 moved)
- Rewinding -> `when/returning-a-session-to-a-state-the-rewind-picker-will-not-offer.md`, 365 file (353 moved)
- Mining first paragraph -> `when/a-transcript-is-evidence-in-an-incident.md`, 58 file (~40 moved)
- Library paragraph moved under The tools; "What it cost" heading removed.

Proposed description wording for the cost occasion (not applied): add ", or when asked what Claude Code work cost" -- though the bank entry now carries it, so the description likely needs nothing.

Validators: llm.kb-validate 0 errors; validate-links 0 broken. Nothing in the brief skipped.

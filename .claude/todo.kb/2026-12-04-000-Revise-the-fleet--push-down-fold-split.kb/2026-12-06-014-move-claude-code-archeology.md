---
managed-by: Skill(llm-subtask)
status: open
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

## Decisions

## Open Questions

## Final report

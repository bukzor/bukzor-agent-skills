---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - CLAUDE.md
  - ../2026-12-04-000-Revise-the-fleet--push-down-fold-split.md
  - ../../../llm-claims-kb/SKILL.md
---

# `llm-claims-kb`: measure its loads

**Parent:** <https:../2026-12-04-000-Revise-the-fleet--push-down-fold-split.md> (wave 1)

## Problem Statement

Do the measurement unit in `CLAUDE.md` for `llm-claims-kb`.

Known going in, from `trash/pilot/fleet.py`, unverified: 69 sessions, 2930 words, of which "Tools provided" is about 1330. 50 sessions loaded it without `llm-claims`, which it depends on; a trigger for that was added 2026-12-04. Count which of the five tools each load ran. A reader of claim files needs only "The mapping" table: report how many loads wrote no claim file.

**Scope (only these files):** this file; `trash/pilot/llm-claims-kb/`.

## Steps

## Decisions

## Open Questions

## Final report

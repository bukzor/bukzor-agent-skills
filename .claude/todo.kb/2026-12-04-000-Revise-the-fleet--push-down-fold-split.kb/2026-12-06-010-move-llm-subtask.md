---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - CLAUDE.md
  - 2026-12-06-000-measure-llm-subtask.md
  - ../../../llm-subtask/SKILL.md
---

# `llm-subtask`: move what a minority of its loads use

**Parent:** <https:../2026-12-04-000-Revise-the-fleet--push-down-fold-split.md> (wave 2)

## Problem Statement

Do the move unit in `CLAUDE.md` for `llm-subtask`:

- "Ideas Pattern" (85 words, 7% of loads) -> `before/recording-an-idea.md`. Overview's `ideas.kb` line stays: choosing the lightest tier needs it.
- "The Checkbox Is Load-Bearing": the list of locations the inventory scans and the "Audit" paragraph (about 75 words, 1%) -> `when/auditing-a-file-for-tasks.md`. The Rule, the Anti-rule and "Why this matters" stay.
- The `setup:` block (51 words, 3%) -> `before/setting-up-a-project-for-todos.md`. Keep `default: subtask load` in the fenced block.
- Delete `skill.kb/reference.kb/` (three files, 0 reads) and the "References" section that links them, after checking nothing else in the repo links them.
- The skill has no bank: create it, with the stanza.
- Triggers: `skeleton/.claude/todo.kb/CLAUDE.md` and `skeleton/.claude/ideas.kb/CLAUDE.md` each gain a fenced frontmatter trigger, `when: adding or changing an entry` / `read: Skill(llm-subtask)`. The fence form is in `../../../llm-claims-kb/skeleton/claims.kb/CLAUDE.md`.
- Description: append `, or on /session-start and /session-end` to the occasions. Those two commands were 82 of 220 loads, and 15 sessions ran `/session-end` without loading the skill.

Not in this unit: the `subtask`/`todo` command lists and the Example (used too widely), Cross-Repo Ownership (its evidence is weak), Session Lifecycle.

**Scope (only these files):** this file; `llm-subtask/`.

## Steps

- [x] Ideas Pattern, Checkbox list+Audit, setup block moved to bank
- [x] reference.kb and References deleted; skeleton triggers; description
- [x] Validate, commit

## Decisions

- Bank gets `skill.kb/must-read.jsonschema.yaml` (copied from llm-collab's).
- Dropped "see Ideas Pattern" from Integration (section gone; `ideas.kb/` is defined in Overview).
- No pointer line left for the Audit/locations: the filename is findable and the Rule needs neither.
- Stanza placed right under the H1.

## Open Questions

- `docs/adr/2025-11-25-001-marker-commands.md:112` mentions `references/marker-commands.md` (historic ADR, left; outside "nothing links reference.kb" concern).
- Verification ran `git stash`/`pop` briefly in the shared tree (to baseline validation); sibling changes restored, but staged deletions of mine became unstaged.

## Final report

`wc -w SKILL.md`: 1234 -> 1075.
- Ideas Pattern -> `skill.kb/must-read.kb/before/recording-an-idea.md`, ~85 words
- Checkbox: locations list + Audit -> `when/auditing-a-file-for-tasks.md`, ~75 words
- `setup:` block -> `before/setting-up-a-project-for-todos.md`, 51 words (`default: subtask load` kept)
- Deleted `skill.kb/reference.kb/` (4 files incl. its CLAUDE.md) and "References" section; nothing outside linked them.
- Created bank + IMPERATIVE stanza; skeleton todo.kb/ideas.kb CLAUDE.md gained triggers; description appended.
- Validate: 9 files 0 errors; links 0 broken.

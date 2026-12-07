---
managed-by: Skill(llm-subtask)
status: open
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

## Decisions

## Open Questions

## Final report

---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - CLAUDE.md
  - 2026-12-06-006-measure-llm-must-read-kb.md
  - ../../../llm-must-read-kb/SKILL.md
---

# `llm-must-read-kb`: move what a minority of its loads use

**Parent:** <https:../2026-12-04-000-Revise-the-fleet--push-down-fold-split.md> (wave 2)

## Problem Statement

Do the move unit in `CLAUDE.md` for `llm-must-read-kb`:

- "No aliasing" (181 words, 1 of 20 loads) -> `before/giving-an-entry-a-second-name.md`.
- "Composition with `procedures.kb/`" (74 words, 2 of 20) -> `when/a-trigger-body-outgrows-its-trigger.md`. File Format's "exceeds ~50 lines" sentence stays and is the pointer.
- Delete `skill.kb/reference.kb/create-new-trigger.md` (1146 words, 0 reads, names a command that does not exist), after checking nothing live links it; remove `reference.kb/` if that empties it.
- The skill has no bank of its own: create it, with the stanza it prescribes.

Not in this unit: "Adoption" (5 of 20 loads, a quarter, so over the owner's bar), Scopes, "When to Use".

**Scope (only these files):** this file; `llm-must-read-kb/`.

## Steps

- [x] Create bank, stanza, two entries; delete reference.kb; repoint; validate

## Decisions

- Stanza placed right after the H1, verbatim from "Skill scope".
- File Format's "~50 lines" sentence now names the entry path instead of the
  removed section title (the pointer the brief called for).
- In the aliasing entry, "(next section)" became "(see `when/a-trigger-body-outgrows-its-trigger.md`)": the only wording change, because the section it pointed at is a sibling file now.
- Composition entry gets no added occasion sentence; its first sentence already is the occasion.
- Deleted all of `reference.kb/` including its CLAUDE.md (it governed only the deleted file). Live links to `create-new-trigger.md`: none.

## Open Questions

- Stale mentions of `create-new-trigger.md` remain in
  `llm-must-read-kb/.claude/todo.md` and `.claude/todo.kb/2026-05-15-000-must-read-slash-command.md` (a todo whose blocker was that file), and in `llm-kb/migrations.kb/.../old_paths.py` (outside scope, a path list). Not edited.
- ADR `docs/dev/adr/2026-08-29-001-No-aliasing...` line 123 says "No aliasing" section in the same file; historical, outside scope.

## Final report

`wc -w SKILL.md`: 1765 -> 1570 (includes +~75 for the stanza).

- No aliasing -> `skill.kb/must-read.kb/before/giving-an-entry-a-second-name.md`, ~190 words
- Composition with `procedures.kb/` -> `skill.kb/must-read.kb/when/a-trigger-body-outgrows-its-trigger.md`, ~85 words
- Deleted `skill.kb/reference.kb/` (create-new-trigger.md 1146 words + CLAUDE.md)
- Bank created; IMPERATIVE stanza added to SKILL.md.

Not done: nothing. Validation: `llm.kb-validate` 66 files, 0 errors; validate-links 0 broken (needs an absolute path; the relative one crashes).

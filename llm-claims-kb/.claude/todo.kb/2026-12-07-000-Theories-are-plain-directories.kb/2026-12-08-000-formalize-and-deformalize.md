---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - CLAUDE.md
  - ../../../SKILL.md
---

# `formalize` and `deformalize`: both ledgers

**Parent:** <https:../2026-12-07-000-Theories-are-plain-directories.md> (wave 1)

## Problem Statement

Move the ledger(s) named below to the plain-directory form. Everything about
the target, the decisions already made and the checks is in this
directory's `CLAUDE.md`.

**Scope:** `formalize/claims.kb/`, `formalize/claims.jsonschema.yaml`, `deformalize/claims.kb/`, `deformalize/claims.jsonschema.yaml`, and in any other file only the references that name those
paths.

The two ledgers cite each other, which is why they are one unit. A sibling unit is moving `llm-must-read-kb` and `llm-kb` at the same time.

## Steps

- [x] Baseline in `trash/migrate/formalize-deformalize/`
- [x] `git mv` both ledgers (`design.claims.md` -> `design.md`, `design.claims.kb/` -> `design/`, four + two theory `.kb/` -> plain)
- [x] Delete 10 stubs/copies: 2 `design.claims.jsonschema.yaml`, 6 theory stubs, 2 `jsonschema/` copies
- [x] Sweep prose, `why:` and headings by sed inside both ledgers; `SKILL.md` x2; two outside files
- [x] Checks, commit

## Decisions

- The old ledger root for the baseline is `claims.kb/design.claims.kb/`, not
  `claims.kb/` (a bare container: flatten of it reports 0 claims). The new
  flatten runs on `claims.kb/`, hence the added root `CLAIMS?` line.
- Fixed three `../SKILL.md` links in the maintenance `CLAUDE.md`s that were
  already broken (they stop one level short); pointed at the real file.
- `formalize/SKILL.md:137` and `deformalize/SKILL.md:79` said bare
  `design.claims.md`; now `claims.kb/design.md`.
- Left `.claude/todo.kb/2026-08-29-000-Rename-the-bare-...md` (open) alone: it
  lists these ledgers' old names as the scope of a superseded rename.

## Open Questions

- `formalize/.../identification/CLAUDE.md` links `../reader/`, which has never
  existed in this ledger (it is deformalize's theory). Left as in baseline.

## Final report

- Schemas kept: none. All ten stubs/copies were `$ref` to the plain claim
  schema. `formalize/claims.jsonschema.yaml` and `deformalize/claims.jsonschema.yaml`
  were already in target form, untouched.
- Open theories created: none (every theory had its `.md`).
- Flatten: identical claims, labels, sigils, arrows in both ledgers; the only
  diffs are the root `CLAIMS?` line and path text inside two prose bodies
  (`DESIGN`, `REDIRECT`). No stderr warnings, no ambiguous labels.
- `llm.kb-validate .`: 944 files, 0 errors. `pytest`: 74 passed.
  `llm-claims-kb-graph`: both acyclic, no dangling `why:`. `llm-claims-kb-mentions`: 0 findings.
- `validate-links`: the only break left is the pre-existing `../reader/`
  above; the 3 `SKILL.md` breaks are fixed.
- Outside edits: `llm-claims/claims.kb/design.claims.kb/notation.kb/a-dissolved-question-is-not-a-verdict.md:30`
  and `.claude/todo.kb/2026-08-16-000-Reconcile-...md:83` (stale
  `formalize/design.claims.kb/run.kb/...` path, one line each).
- Leftover grep hits for old fragments: `.claude/todo.kb/2026-08-29-000-Rename-...md:25-26`
  (open todo, see Decisions); `docs/dev/devlog/2026-08-16-000-...md:15,105` (historical).

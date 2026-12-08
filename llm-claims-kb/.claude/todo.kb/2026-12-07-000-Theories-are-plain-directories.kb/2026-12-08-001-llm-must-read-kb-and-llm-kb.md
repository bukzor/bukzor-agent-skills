---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - CLAUDE.md
  - ../../../SKILL.md
---

# `llm-must-read-kb` and `llm-kb`: both ledgers

**Parent:** <https:../2026-12-07-000-Theories-are-plain-directories.md> (wave 1)

## Problem Statement

Move the ledger(s) named below to the plain-directory form. Everything about
the target, the decisions already made and the checks is in this
directory's `CLAUDE.md`.

**Scope:** `llm-must-read-kb/claims.kb/`, `llm-must-read-kb/claims.jsonschema.yaml`, `llm-kb/claims.kb/`, `llm-kb/claims.jsonschema.yaml`, and in any other file only the references that name those
paths.

Six files in the first cite the second, which is why they are one unit. `llm-must-read-kb` has a theory named `policy.kb`: read its schema before deciding whether it keeps the suffix. A sibling unit is moving `formalize` and `deformalize` at the same time. `llm-kb`'s link check has 16 files with broken links before you start; that is the baseline, not yours to fix.

## Steps

- [x] Baseline in `trash/migrate/001/`: flatten (both ledgers), `llm.kb-validate-links` (both skills), graph
- [x] `git mv` + `git rm`: `design.claims.md` -> `design.md`, `design.claims.kb/` -> `design/` (both ledgers); `design.claims.jsonschema.yaml` gone (both)
- [x] `llm-must-read-kb`: seven theories `X.kb/` -> `X/` (delivery, firing, grammar, instance, occasions, policy, pullers), seven stubs gone
- [x] Sweep `why:` and prose inside both ledgers; `CLAUDE.md` of both skills
- [x] `flatten.py`: `CITE` reads plain theory directories (see Decisions)
- [x] Checks

## Decisions

- `policy` loses the suffix: `policy.jsonschema.yaml` was `$ref: "../design.claims.jsonschema.yaml"`, which is the plain claim schema. No `force:` field. Same for all seven stubs, so none kept.
- `llm-must-read-kb/claims.jsonschema.yaml` and `llm-kb/claims.jsonschema.yaml` already existed in the target form; untouched.
- No open theories (every `X.kb/` had an `X.md`); no root `claims.md` written.
- Deviation: `lib/python/llm_claims_kb/flatten.py` `CITE` only recognised `X.kb/` path segments, so after the move prose cites such as `../firing/every-firing-trigger-is-installed.md` stopped rendering as labels (flatten text differed on 2 lines). Widened to `(?:\.kb)?/` and added `DescribeProseCites` in `flatten_test.py`. Another unit may touch the same file; merge accordingly.
- Left alone, as records or out of scope (see report).

## Open Questions

- `llm-kb/skill.kb/quality-passes.kb/one-home.md:29` links into `docs/dev/claims.kb/design.claims.kb/principles.kb/`; that path is the docs-dev unit's to move and the link must follow it.

## Final report

- Flatten: same 54 claims/8 theories and 14 claims/1 theory; labels, sigils, arrows identical. Text differs only on path strings that were themselves renamed (header line, MONOTONE, COMPACTION?, LEDGER_HOME!). Run on `claims.kb/`: only the extra root line `CLAIMS?`, as expected. Stderr empty, no label warnings.
- `llm.kb-validate .`: 944 files, 0 errors. `validate-links`: both skills byte-identical to baseline (llm-kb's 16 broken files remain, mr 0). pytest: 75 passed. Graph: acyclic, same two cross-ledger notes as baseline, paths renamed only.
- Kept suffixes / schemas: none. Open theories created: none.
- Leftover old-path lines (all historical or another unit's): open todo `.claude/todo.kb/2026-08-29-000-Rename-the-bare-claims-kb-children-...md:28` (open plan listing the six old ledgers; not edited), devlog `docs/dev/devlog/2026-08-27-000-...md:146-148`, `llm-kb/.claude/todo.kb/2026-08-23-005-...kb/2026-08-23-001-...md:40` (parent status: done), `llm-kb/migrations.kb/2026-11-25-001-...` (migration record and its `old_paths.py`), `llm-kb/skill.kb/quality-passes.kb/one-home.md:29` and `llm-design-kb/docs/dev/claims.kb/design.kb/migration.kb/the-older-ledgers-take-bare-subject-tokens.md:19` (docs-dev / llm-design-kb units).

---
managed-by: Skill(llm-subtask)
status: open
---

# Theories are plain directories

**Priority:** High -- every ledger written in the old form is one more to migrate
**Complexity:** Medium -- mechanical per ledger, but about 230 references in this repo alone
**Context:** 2026-12-07, session 29047d18. The ruling is the `[!@bukzor]`
callout in `../../SKILL.md`, "Layout".

## Problem Statement

A theory was `X.md` beside `X.kb/`, with an `X.jsonschema.yaml` stub beside
that. Of 73 such stubs in this repo's ledgers, 70 only point back at the claim
schema. The owner ruled that a ledger has no `.kb` inside it unless the schema
changes there: a theory is `X.md` beside a plain `X/`.

## Implementation Steps

- [x] State the rule in `SKILL.md` and
      `skill.kb/must-read.kb/before/giving-a-claim-its-own-directory.md`
- [x] `ledger.py` reads both forms; every existing ledger flattens to the same
      text as before
- [x] `llm-design-kb/skeleton/`: plain theories, six schema stubs and a
      schema copy gone; `technical-policy.kb/` keeps its suffix. This
      skill's skeleton holds no theory
- [ ] `Skill(llm-kb)`: say that a ledger is the exception to "what elaborates
      `X.md` goes under `X.kb/`", or point at this skill for it
- [x] Migrate this repo's ledgers: `git mv`, delete the stubs, sweep `why:`
      and prose references (`SKILL.md`, "Renames"). The six
      `design.claims.kb/` become `design/` in the same move. Units, in waves
      ordered so that no two running units touch one file:
  - Wave 1:
    - [x] `2026-12-07-000-Theories-are-plain-directories.kb/2026-12-08-000-formalize-and-deformalize.md` (0bbed6f)
    - [x] `2026-12-07-000-Theories-are-plain-directories.kb/2026-12-08-001-llm-must-read-kb-and-llm-kb.md` (dfc9606; `flatten` now reads a
      prose cite through a plain theory directory)
  - Wave 2:
    - [x] `2026-12-07-000-Theories-are-plain-directories.kb/2026-12-08-002-llm-design-kb.md` (daa6e43)
  - Wave 3:
    - [x] `2026-12-07-000-Theories-are-plain-directories.kb/2026-12-08-003-llm-claims.md` (65c17ac; also repaired nine
      `verify:` paths and a test that were broken before the move)
  - Wave 4:
    - [x] `2026-12-07-000-Theories-are-plain-directories.kb/2026-12-08-004-docs-dev.md` (8cc9431;
      `principles.kb` keeps its suffix, its schema is the policy one)
  - Closed 2026-12-08 (accepted: coordinator, session 29047d18). Commits
    0bbed6f..8cc9431; the handoff files are in
    `git log -- '*2026-12-07-000-Theories*.kb/'`. 73 schema stubs and copies
    are gone; every ledger flattens to the same labels, sigils and arrows
  - Not migrated here: `subagent-handoffs/claims.kb/`, left to the session
    rewriting that skill
- [ ] The scans in the quality passes and in `SKILL.md` that name
      `<name>.claims.kb/` or `*.kb` paths
- [ ] Ledgers in other repos, and paths into this repo's ledgers from
      `~/.claude`. Surveyed 2026-12-08 with `bukzor-homedir-archeology find
      -path '*claims.kb/*' -name CLAUDE.md` (a floor: it sees only ledgers
      holding a `CLAUDE.md`). In the old form, under `~`:
      `.claude/docs/dev/claims.kb`, `docs/dev/user-attention.claims.kb`,
      `claude/{binary-messaging/docs/dev,bukzor-packaging}/claims.kb`,
      `claude/mitmproxy/keying.claims.kb`, and under `repo/github.com/`:
      `bukzor.sandbox/docs/dev/claims.kb` and its `bukzor-tea.git` and
      `my-own-shadertoy` checkouts, `bukzor/ideation.epistemics`
      (`kb-dynamics/docs/dev/claims.kb`, `session-model/session-model.claims.kb`),
      `bukzor/private.bukzor-llc` (two), `bukzor/private.meta-reasoning-corpus`
      (two), `bukzor/prototype.agent-harness/docs/dev/claims.kb`,
      `bukzor/prototype.personal-reasoning-management/docs/dev/design.claims.kb`

## Left by the migration

- Under `docs/dev/claims.kb/`, `design` and `strata` were two ledgers and
  are now two theories of one root, on the coordinator's reading of the
  ruling. That put two pairs of labels in one namespace (`JUNCTURE`,
  `MIGRATE`; a third, `PURPOSE`, collides with an import) and four words
  in contention between the two theories (extension, migration, occasion,
  trigger). Either the labels and ontologies are reconciled, or a bare
  `claims.kb/` holds ledgers and not theories. The owner's to rule
- [ ] The repo root's `.claude/todo.md` names old paths on 26 lines (listed
      in the unit reports, in git). It carried another session's edits
      throughout, so no unit committed it
- [ ] `docs/dev/claims.kb/strata/` `engine_tower/tests/test_tower.py`: loads
      again, 63 pass and 3 fail. Its reader of the theory order predates
      two theories and path-valued `why:`
- [ ] `llm-design-kb/docs/dev/claims.kb/design/operation/the-skeleton-is-copied-not-generated.md`
      still says a rung has "no `.kb/` beside it"
- Finished todos keep their old paths, so three more files fail the link
  check than before

## Open Questions

- An open theory used to be `X.kb/` with no `.md`. It now needs its `.md`
  with `standing: open`. Does any ledger have one to convert?
- `dot` labels a cluster with the directory's name, so a plain theory is
  drawn without `.kb`. Fine, or should the drawing mark theories otherwise?

## Success Criteria

- [ ] `find . -path '*claims.kb/*' -name '*.kb'` lists only directories whose
      schema differs from the ledger's
- [ ] `llm.kb-validate` and `uv run pytest` pass; `llm-claims-kb-graph` reports
      no dangling `why:` in any ledger

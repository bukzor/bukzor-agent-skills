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
- [ ] Migrate this repo's ledgers: `git mv`, delete the stubs, sweep `why:`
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
    - [ ] `2026-12-07-000-Theories-are-plain-directories.kb/2026-12-08-004-docs-dev.md`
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

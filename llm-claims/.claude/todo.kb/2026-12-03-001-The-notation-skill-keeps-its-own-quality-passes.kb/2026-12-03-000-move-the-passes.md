---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - ./CLAUDE.md
  - ../2026-12-03-001-The-notation-skill-keeps-its-own-quality-passes.md
  - ../../../claims.kb/design.claims.kb/purpose.kb/the-notation-skill-is-whole-without-its-file-form.md
  - ../../../../docs/dev/claims.kb/design.claims.kb/authorship.kb/each-skill-keeps-passes-occasions-and-a-sweep.md
  - ../../../skill.kb/CLAUDE.md
  - ../../../../llm-claims-kb/skill.kb/CLAUDE.md
  - ../../../../llm-claims-kb/skill.kb/quality-passes.kb/CLAUDE.md
  - ~/.claude/must-read.kb/before/writing-agent-facing-instruction.md
---

# Move the notation's quality passes into `llm-claims`

**Parent:** `../2026-12-03-001-The-notation-skill-keeps-its-own-quality-passes.md`
(wave 1; its section "Move the notation's passes here", first three items)

## Problem Statement

The owner ruled (`SKILL_BOUNDARY`) that `llm-claims` is everything an agent
needs to work in the notation, and depends on `llm-claims-kb` for nothing.
Today the passes that judge the notation live in `llm-claims-kb`, so an agent
improving a ledger in a chat or in one file has no pass and no sweep. Your
unit moves them.

The reader to write for: an agent holding only `Skill(llm-claims)`, with a
ledger in a chat or a single file and no frontmatter, no directory and no
`llm-claims-kb-*` command. Each pass you land in `llm-claims` must be usable
by that agent as written.

What to do:

- Create `llm-claims/skill.kb/quality-passes.kb/`, its index
  `llm-claims/skill.kb/quality-passes.md`, and the sweep
  `llm-claims/skill.kb/procedures.kb/run-quality-passes.md`, in the fleet's
  layout. Update "What belongs here" in `llm-claims/skill.kb/CLAUDE.md`, and
  replace its section "Quality passes belong here" with what is now true.
- Split five of `llm-claims-kb`'s passes: `standing-honesty`,
  `ruling-fidelity`, `corollaries`, `confinement`, `smoothing`. The quality,
  what a finding means, and the repair go to `llm-claims`, stated for a
  ledger in any form. What stays in `llm-claims-kb` is what the file form
  adds: the scan command, anything about frontmatter or directories. Each
  remaining file cites the pass it extends, and is deleted if nothing
  remains. `graph-health` and `stamp-freshness` look file-only to me; check,
  and split them too if part of either judges the notation.
- `llm-claims-kb`'s sweep runs `llm-claims`' sweep first. It already runs
  `llm-kb`'s that way; follow that precedent.
- Occasions in `llm-claims-kb/skill.kb/must-read.kb/` that pointed at a moved
  pass point at its new home. Citing `llm-claims` from `llm-claims-kb` is the
  allowed direction.

Leave out, because a later unit owns them: every file under
`llm-claims/skill.kb/must-read.kb/`, `llm-claims/SKILL.md`, and any new pass
or new test (the plan's section "Add what the field session learned"). Move
and restate; add nothing. `llm-claims-kb/SKILL.md` belongs to a sibling
running in parallel. If either `SKILL.md` needs a line changed for your move
to be reachable, say which line in Open Questions.

A second sibling is changing what `+` and `!` mark (the plan
`../2026-12-03-000-Compound-sigils--an-open-question-with-a-held-answer.md`).
Carry `standing-honesty` across with its present meaning; the later unit
rewords it.

**Scope (only these files):** `llm-claims/skill.kb/CLAUDE.md`,
`llm-claims/skill.kb/quality-passes.md`, `llm-claims/skill.kb/quality-passes.kb/**`,
`llm-claims/skill.kb/procedures.kb/**`, `llm-claims-kb/skill.kb/**`, this file.

**Checks:** from the repo root, `llm.kb-validate` and
`llm-kb/bin/llm.kb-validate-links`: no finding that is new with your commits.
Then run `llm-claims-kb`'s sweep, as you left it, on
`llm-claims/claims.kb/design.claims.kb/`, far enough to show every step
resolves to a file that exists; report what it found, and repair nothing in
that ledger.

## Steps

## Decisions

## Open Questions

## Final report

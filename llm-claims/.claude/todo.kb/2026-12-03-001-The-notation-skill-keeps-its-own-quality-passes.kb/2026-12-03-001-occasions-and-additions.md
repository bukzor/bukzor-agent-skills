---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - ./CLAUDE.md
  - ../2026-12-03-001-The-notation-skill-keeps-its-own-quality-passes.md
  - ../../../claims.kb/design.claims.kb/purpose.kb/the-notation-skill-is-whole-without-its-file-form.md
  - ../../../skill.kb/CLAUDE.md
  - ../../../skill.kb/quality-passes.md
  - ../../../skill.kb/procedures.kb/run-quality-passes.md
  - ../../../SKILL.md
  - ../../../claims.kb/design.claims.kb/notation.kb/a-held-answer-takes-a-compound-mark.md
  - ../../../../docs/dev/claims.kb/design.claims.kb/authorship.kb/each-skill-keeps-passes-occasions-and-a-sweep.md
  - ~/.claude/must-read.kb/before/writing-agent-facing-instruction.md
---

# Occasions for the notation's passes, and what the field session learned

**Parent:** `../2026-12-03-001-The-notation-skill-keeps-its-own-quality-passes.md`
(wave 2; the rest of "Move the notation's passes here", and all of "Add what
the field session learned")

## Problem Statement

Wave 1 gave `llm-claims` its own quality passes and sweep (commit aa0faaf),
and taught it the compound marks `?+` and `?!` (commit cf9fffa). Nothing in
`llm-claims/skill.kb/must-read.kb/` points at the passes yet, so an agent
holding only `Skill(llm-claims)` still never meets them. Your unit connects
them, and adds the passes a field session showed were missing. The parent
plan describes each addition with its walk, finding, repair, occasions and
field instance; this brief does not repeat them.

The reader to write for is the one the plan's first success criterion names:
an agent with only `Skill(llm-claims)` loaded and a one-file ledger to
improve. Test your occasions against that agent. The field session is the
counterexample to design for: its agent signed derivations `+` through a
whole sitting of *editing* a ledger file, because the only entry holding the
test fires on *presenting* claims.

What to do:

- The plan's remaining items under "Move the notation's passes here": word
  each occasion so it fires for a ledger in a file as well as in a chat, and
  have `before/signing-a-claim.md` link `llm-claims`' own `ruling-fidelity`.
- The plan's first three additions: the claim-freshness pass, the
  residual-judgment test in standing honesty, and the stated-choices pass.
  Each new pass joins the index and the sweep at a tier you choose and
  justify.
- Standing honesty was carried across with its old meaning. Reword it for
  the compound marks: a signed claim is a stipulation, or it is open and
  held. The wording to agree with is the Sigils section of `SKILL.md` and
  the claim `HELD` in your required reading. Where the residual-choice test
  is already stated in `SKILL.md`, the pass cites it; one home.
- The plan's fourth addition (approval to record a claim signs nothing) was
  already written into `before/signing-a-claim.md` by a wave-1 unit. Check
  that it covers the field instance and tick it; add only what is missing.

Follow-ups that wave 1 left for you, each in your scope:

- `llm-claims-kb/SKILL.md`, where it describes its sweep: it now runs
  `Skill(llm-kb)`'s and `Skill(llm-claims)`' first, and the notation passes
  are `llm-claims`'.
- `llm-claims/SKILL.md`, Theories, the Confinement bullet restates the five
  dispositions that `quality-passes.kb/confinement.md` holds. One home.
- `llm-claims/skill.kb/quality-passes.kb/graph-health.md` names
  `Skill(llm-claims-kb)` in its draft marker. Say where the pass came from
  without sending the reader there.
- `llm-claims-kb`'s sweep and its `graph-health.md` write
  `bin/llm-claims-kb-graph` where the path from the repo root is
  `llm-claims-kb/bin/llm-claims-kb-graph`. Check how sibling commands are
  written there and make these agree.
- `llm-design-kb`'s `run-quality-passes.md` says the kb sweep runs
  `Skill(llm-kb)`'s in turn; it now runs both.

The owner has ruled that a signpost is not a dependency (`SKILL_BOUNDARY`):
the lines in `llm-claims` that send a reader to `Skill(llm-claims-kb)` at the
moment they serialize stay. Any other mention of `llm-claims-kb` under
`llm-claims/SKILL.md` or `llm-claims/skill.kb/` goes, or is listed in Open
Questions with the reason it must stay.

Leave out: `llm-claims/claims.kb/` (file nothing there; a design decision you
make goes in Decisions), the python library, `review-open-questions/` (a
sibling runs there in parallel), and repairs to any ledger a pass finds
fault with.

**Scope (only these files):** `llm-claims/SKILL.md`, `llm-claims/skill.kb/**`,
`llm-claims-kb/SKILL.md`, `llm-claims-kb/skill.kb/**`, the one
`run-quality-passes.md` under `llm-design-kb/`, this file.

**Checks:** from the repo root, `llm.kb-validate` and
`llm-kb/bin/llm.kb-validate-links`: no finding new with your commits. Then
the plan's three success criteria. For the first, walk it as that agent
would: start from `ls -RF llm-claims/skill.kb/must-read.kb/` and report, for
each pass, the occasion that reaches it. For the second, report the grep's
output with each remaining line classed as a signpost.

## Steps

## Decisions

## Open Questions

## Final report

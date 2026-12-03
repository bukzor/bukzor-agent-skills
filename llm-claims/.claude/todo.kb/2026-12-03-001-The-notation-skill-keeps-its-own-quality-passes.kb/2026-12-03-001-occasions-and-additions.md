---
managed-by: Skill(llm-subtask)
status: done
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

- [x] passes: standing-honesty reworded, claim-freshness, stated-choices; index, sweep
- [x] occasions: new bank entries; existing ones worded for a file; signing-a-claim
- [x] plan's fourth addition (approval to record signs nothing): covered by
      wave 1's text; added the field instance's shape, approval of a batch
- [x] follow-ups: both `SKILL.md`s, graph-health marker, command paths, design-kb sweep
- [x] checks, success criteria
- [x] commit

## Decisions

- Tiers. `stated-choices` is Tier 2 (an arrow added, or a ring found): its
  finding makes signatures wrong, as standing-honesty's does, and it is cheap
  over touched claims. `claim-freshness` is a new Tier 3: it runs checks and
  reads code, and its condition is about the world, not the edit; its two
  occasions fire it directly.
- Five new entries, each named for an activity, since the field agent was
  *editing*: `after/editing-a-ledger.md` (the per-edit passes),
  `before/committing-or-handing-off-a-ledger.md` (the sweep),
  `before/working-from-a-ledger-you-did-not-write-this-session.md` and
  `after/building-what-a-ledger-describes.md` (freshness),
  `when/improving-or-consolidating-a-ledger.md` (freshness, stated choices,
  smoothing, in that order). `smoothing.md` is unchanged: the entry orders the
  three rather than the walk gaining a fifth question.
- Residual-choice test: `SKILL.md` Sigils stays its one statement.
  `standing-honesty.md` holds the walk and repair and cites it;
  `before/presenting-claims-to-the-user.md` cites the pass.
- Standing honesty asks what makes each `+`/`!` true and re-marks a claim
  evidence would settle `?+`/`?!`. It rules on none of the three open cases
  `HELD` lists (unchecked fact, glyph order, declined alternative).
- The sweep's standing-honesty row now applies on "a claim written, or a sigil
  changed": going bare or signed is decided at every claim written.
- `llm-claims-kb`'s per-edit and consolidation entries each gained a pointer to
  the notation's entry, so a kb agent meets the new passes at the same
  occasions. Command paths follow `llm-kb`'s sweep, which writes
  `llm-triggers/bin/llm-triggers-lint` from the repo root.
- `llm-claims-kb/SKILL.md` keeps `bin/llm-claims-kb-graph` in Renames and
  Tools: that file sits at the skill root, where the path is right.

## Open Questions

- [ ] Three `llm-claims-kb` mentions stay under `llm-claims/skill.kb/`, all in
      maintenance guides, none read by an operator: `CLAUDE.md:39` (the
      owner's ruling, recorded), `CLAUDE.md:46` and
      `quality-passes.kb/CLAUDE.md:7` (where file-form content goes). A guide
      cannot state the boundary without naming the other side.
- [ ] `llm-claims/SKILL.md`'s description fires on a conversation's claims
      and sends "a ledger kept as files" to `llm-claims-kb`. An agent handed a
      one-file ledger has no clause that loads this skill. Owner's call: the
      description is the allowed signpost.
- [ ] The parent plan's boxes for this wave are the coordinator's to tick.
- [ ] `before/presenting-claims-to-the-user.md` says nothing of how a `?+` is
      presented (an ask, or a veto offer). Left as the compound-marks unit
      left it.

## Final report

Checks: `llm.kb-validate .` 901 files, 0 errors. `llm.kb-validate-links .`
44 files with broken links, the same list as before my edits.
`llm-triggers-lint` on `llm-claims` and `llm-claims-kb`: 0 errors.

Criterion 1, from `ls -RF llm-claims/skill.kb/must-read.kb/`:

| Pass | Occasion that reaches it |
|---|---|
| standing-honesty | `after/editing-a-ledger`, `before/presenting-claims-to-the-user`; sweep |
| graph-health, corollaries, ruling-fidelity, confinement | `after/editing-a-ledger`; sweep (`before/committing-or-handing-off-a-ledger`); ruling-fidelity also `before/signing-a-claim` |
| stated-choices | `after/editing-a-ledger`, `when/improving-or-consolidating-a-ledger`; sweep |
| claim-freshness | `before/working-from-a-ledger-you-did-not-write-this-session`, `after/building-what-a-ledger-describes`, `when/improving-or-consolidating-a-ledger`; sweep Tier 3 |
| smoothing | `when/improving-or-consolidating-a-ledger` |

Criterion 2, `grep -rn 'llm-claims-kb' SKILL.md skill.kb/`: 7 lines.
Signposts at serialization, allowed: `SKILL.md:3` (description), `:125`
(`todo: true` in files), `:212` (a ledger kept as files),
`when/the-context-or-session-is-ending.md:13`. The other three are the
maintenance-guide lines in Open Questions. The dependency
(`signing-a-claim.md`) and the graph-health marker are gone.

Criterion 3, `llm-claims-kb`'s sweep on both ledgers in this repo: every step
resolves; findings as wave 1 reported, none new (I touched no ledger). Graph
acyclic, no red `why:` (22 and 7 components); mentions 6 and 9 unresolved;
ownership 1 contending double (`carrier`).

Results: `llm-claims/skill.kb/quality-passes.kb/{standing-honesty,claim-freshness,stated-choices}.md`,
`llm-claims/skill.kb/must-read.kb/`, `llm-claims/skill.kb/procedures.kb/run-quality-passes.md`.

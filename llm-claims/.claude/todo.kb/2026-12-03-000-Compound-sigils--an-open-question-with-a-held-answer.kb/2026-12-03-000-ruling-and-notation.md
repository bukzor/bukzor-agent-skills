---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - ./CLAUDE.md
  - ../2026-12-03-001-The-notation-skill-keeps-its-own-quality-passes.kb/CLAUDE.md
  - ../2026-12-03-000-Compound-sigils--an-open-question-with-a-held-answer.md
  - ../../../CLAUDE.md
  - ../../../claims.kb/design.claims.kb/notation.md
  - ~/.claude/must-read.kb/before/writing-agent-facing-instruction.md
---

# The ruling, and the notation that teaches it

**Parent:** `../2026-12-03-000-Compound-sigils--an-open-question-with-a-held-answer.md`
(wave 1; its first three Implementation Steps)

## Problem Statement

The owner ruled on 2026-12-03 that `+` and `!` sign stipulations, and that an
open question with a held answer is marked `?+` or `?!`. The parent plan
quotes the ruling and gives the agent's reading of it. One ledger already
uses the marks; the skill that defines the notation does not know them. Your
unit makes the skill say it: the ruling filed in the notation's design
ledger, and the texts an agent reads when it writes or signs a claim.

Readers of your result: every agent that loads `Skill(llm-claims)`, and three
sibling units that take your wording as given. One works in parallel on the
file form (`./2026-12-03-001-file-form.md`); two follow you.

The field instance is the ledger
`~/repo/github.com/bukzor.sandbox/sandbox-repo.kb/github.com/bukzor-sandbox/bukzor-tea.git/docs/dev/claims.kb/generalized-mvc.md`:
its header defines the marks as they were applied, and its commit 558641b
shows each re-marking. Read it only as far as you need an example.

What to do:

- File the ruling in `claims.kb/design.claims.kb/notation.kb/`. The owner's
  three quoted sentences are `standing: user`. The reading (the five bullets
  in the plan) is the agent's: the owner asked for it to be applied to the
  field ledger, which is not the same as asserting it. Sign it accordingly.
- Reconcile the claims the plan lists under Current Situation. Amend, or
  retract by the skill's own procedure, any agent claim the ruling
  contradicts. Do not silently contradict one, and do not rewrite a
  `standing: user` claim's sense.
- `OPEN_WORD` is the owner's, one day older, and says "open" names only `?`.
  My reading, for you to test and not to assume: there is no conflict,
  because a `?+` or `?!` claim carries the `?` and is open, so every rule
  that reads "open" still reads these. If the claim's text does not bear
  that reading, say so in Open Questions and leave the claim as it is.
- File the plan's three Open Questions as open claims, each naming what would
  close it. They are the owner's to rule on; do not settle them.
- `SKILL.md`: the Core block's sigil sentence and worked example, the Sigils
  section, and the scan regex. The Core block is shared verbatim with the
  owner's claude.ai preferences, so keep the change to it as small as carries
  the ruling. Apply the skill to its own text: the repo's ledgers and
  `SKILL.md` examples you touch should use the marks correctly.
- The two `must-read.kb/` entries in scope. A sibling unit later adds an
  unrelated occasion to `before/signing-a-claim.md`; change only what the
  ruling requires there.

Leave out: `llm-claims-kb` entirely (the sibling's), `review-open-questions`,
`skill.kb/` beyond the two entries, and any sweep of other ledgers. The
`standing:` frontmatter cannot yet express a held open claim; that is the
sibling's unit. Until it lands, file such a claim as `standing: open` and say
who holds it in the body.

Report in Decisions the final wording of the sigil rule in one or two
sentences: the two later units cite it.

**Scope (only these files):** `llm-claims/claims.kb/design.claims.kb/notation.md`,
`llm-claims/claims.kb/design.claims.kb/notation.kb/**`, `llm-claims/SKILL.md`,
`llm-claims/skill.kb/must-read.kb/when/you-notice-an-underdetermined-choice.md`,
`llm-claims/skill.kb/must-read.kb/before/signing-a-claim.md`, this file.

**Checks:** from the repo root, `llm.kb-validate`, `llm-claims-kb-graph`,
`llm-claims-kb-mentions`, `llm-kb/bin/llm.kb-validate-links`: no finding that
is new with your commits.

## Steps

## Decisions

## Open Questions

## Final report

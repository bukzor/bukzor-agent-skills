---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - ./CLAUDE.md
  - ../2026-12-03-001-The-notation-skill-keeps-its-own-quality-passes.kb/CLAUDE.md
  - ../2026-12-03-000-Compound-sigils--an-open-question-with-a-held-answer.md
  - ../../../claims.kb/design.claims.kb/notation.kb/a-signed-claim-is-a-stipulation-or-it-is-open.md
  - ../../../claims.kb/design.claims.kb/notation.kb/a-held-answer-takes-a-compound-mark.md
  - ../../../claims.kb/design.claims.kb/notation.kb/open-names-only-the-question-mark.md
  - ../../../../review-open-questions/SKILL.md
  - ~/.claude/must-read.kb/before/writing-agent-facing-instruction.md
---

# Where a held open claim falls in the review tally

**Parent:** `../2026-12-03-000-Compound-sigils--an-open-question-with-a-held-answer.md`
(wave 2; its fifth Implementation Step)

## Problem Statement

The notation now has `?+` and `?!`: an open question whose holder, the agent
or the user, works from an answer. Wave 1 filed the ruling (`STIP_OR_OPEN`),
the agent's reading (`HELD`), and the file form (`standing: open` with
`holder:`, commit f8461c9). `Skill(review-open-questions)` walks a body of
work's unruled items with the user and tallies them. It knows an open
question and a standing recommendation (`+`), and nothing between. Your unit
places the held open claim in that skill.

Reader: an agent about to present a batch of items for the user's ruling.
What it needs to know is what to do differently with a held open claim.

Fixed for you:

- `OPEN_WORD`, the owner's: "open" names only a `?`-marked claim. A compound
  carries the `?`, so it is open, and a rule that reads "open" reads it.
- A `+` is now a stipulation: the agent's choice, standing until vetoed. A
  judgment that evidence would settle is no longer a `+`.

Yours to settle and report: whether a held open claim is tallied with open
questions, with standing recommendations, or on its own line, and what the
skill asks the user about one. Two things bear on it. The claim's text names
what would close it, and that is often evidence, not a ruling, so asking the
user to rule may be the wrong move. And a `?!` is the user's own held answer,
which the user need not be asked about at all. Wave 1 coined "held open
question" for the compounds, in a note on `OPEN_WORD`; keep it or better it,
and use one phrase throughout.

Second, smaller task: the flatten legend and the dot legend in
`llm-claims-kb` gloss the marks in words chosen before the ruling's wording
existed. Make both agree with the Sigils section of `llm-claims/SKILL.md`,
which you read but do not edit. Keep the tests passing.

**Scope (only these files):** `review-open-questions/**`,
`llm-claims-kb/lib/python/llm_claims_kb/flatten.py`, `dot.py` and their tests
in that directory, this file.

**Checks:** `uv run pytest -q` in `llm-claims-kb/`; from the repo root
`llm.kb-validate` and `llm-kb/bin/llm.kb-validate-links`: no finding new
with your commits.

## Steps

## Decisions

## Open Questions

## Final report

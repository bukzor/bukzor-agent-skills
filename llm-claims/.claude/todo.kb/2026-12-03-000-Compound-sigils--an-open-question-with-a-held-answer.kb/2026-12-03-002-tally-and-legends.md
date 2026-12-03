---
managed-by: Skill(llm-subtask)
status: done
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

- [x] `review-open-questions/SKILL.md`: place the held open question
- [x] `flatten.py` LEGEND and `dot.py` gloss: agree with the Sigils section
- [x] Checks, commit

## Decisions

- **Its own line in the tally**, neither open question nor standing
  recommendation. Species there is what silence does; for a held open
  question work proceeds on the answer (unlike `?`) and silence settles
  nothing (unlike `+`), as `settle-at-the-cheapest-judge.md` reads in HELD.
- **What the skill asks.** Nothing, by default: a held open question names
  its own court, usually evidence, so it closes by check or witness, and an
  owner ruling on it would be a false judge (the skill's existing law).
  It reaches the owner only when its text names their ruling as the closing
  event, or when much rests on an answer whose evidence is dear; the
  question is then "proceed on this answer, or buy the evidence first?",
  a cost call. A `?!` is reported, never asked about. Otherwise it is listed
  among the non-decisions with its holder and closing event.
- **Phrase kept:** "held open question", Wave 1's coinage in OPEN_WORD's
  note; it composes with "open question" and needs no edit outside scope.
- Also aligned: the Registers acceptance rule with HELD's Acceptance bullet
  (`!`, or `?!` when evidence is still owed), and the standing scan now
  greps `holder:` too.
- Legends: bare is "stands on its premises" (the Sigils section's words),
  `+`/`!` are "stipulation", `?` "nobody holds an answer to".

## Open Questions

- The DRAFT callout in `review-open-questions/SKILL.md` covers "every clause
  on held open questions in this file", since three of them are mid-sentence.
  If one marker per clause is wanted, that is a follow-up.

## Final report

Checks: `uv run pytest -q` in `llm-claims-kb/`, 72 passed; `llm.kb-validate`
clean; `llm-kb/bin/llm.kb-validate-links` exits 2 on 116 lines of findings,
none naming a file this unit touched. No deviations from the brief.
Results live in `review-open-questions/SKILL.md` (opening species list, the
held-open-question paragraph after "By witness", the tally line, the audit
lists, Registers), `LEGEND` in `flatten.py`, `dot_legend()` in `dot.py`.

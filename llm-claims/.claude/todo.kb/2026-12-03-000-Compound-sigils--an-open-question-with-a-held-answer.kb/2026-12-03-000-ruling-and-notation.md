---
managed-by: Skill(llm-subtask)
status: done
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

- [x] File the ruling (user), the reading (agent), three open claims
- [x] Reconcile the six listed claims, and test OPEN_WORD
- [x] `SKILL.md` and the two `must-read.kb/` entries
- [x] Checks, then commit

## Decisions

- **The sigil rule, as the manual now words it:** `+` and `!` sign a
  stipulation, a claim its signer's act makes true. A claim that evidence
  would settle is an open question: `?` when nobody holds an answer, `?+`
  or `?!` when the agent or the user works from one, its text naming what
  would close it.
- Two claims carry the ruling. STIP_OR_OPEN (`standing: user`) holds the
  three quotes, checked against the transcript of session d92bb7b9 and
  addressed by line. HELD (`standing: agent`) holds the reading.
- Bare is not narrowed in the manual. The narrowing contradicts SIGNATURE,
  which is the owner's ("a checkable fact"), so it is filed as a plain `?`
  (UNCHECKED_FACT) and `SKILL.md` keeps SIGNATURE's wording. The other two
  questions are held by the agent: `standing: open`, holder in the body.
- OPEN_WORD bears the coordinator's reading. The owner's words reserve
  "open" for "?-marked", and a compound is `?`-marked. A marked note in the
  claim says so; its sense is unchanged.
- Reconciliation. STIP (agent) is amended: its last paragraph said `?` is
  "a question about willingness, not about evidence", which the ruling
  contradicts. PLUS_DUTY's draft paragraph is amended by one sentence.
  SIGNATURE, OPEN_ENOUGH and OPEN_WORD each gain a `[!DRAFT]` note and keep
  their text. GRAIN gains one sentence. PROVISIONAL is untouched: nothing
  in it conflicts, and its scan finds both compounds unchanged.
- The scan regex stands: `[A-Z_][?+]` matches `XY?+` and `XY?!` (tested).
  A second scan, `[A-Z_]\?[+!]`, finds the held answers alone.
- Core block: the sigil sentence, plus the example. MULTIBYTE becomes
  `?+`; DECODER becomes `+` and its text a plan, so the block still shows
  a `+`; policy 3 accepts DECODER, since accepting a hypothesis no longer
  yields `!`.
- Addresses are written "d92bb7b9, line 449": the `#L449` form is a new
  finding in `llm-claims-kb-mentions` (VOICE names the collision).

## Open Questions

- Beyond the brief's list, inside its files: an acceptance rule. The
  user's acceptance of a `?+` gives `!` only when their ruling is the
  closing event, else `?!`; approval to record a claim signs nothing. It
  is a bullet in HELD, a paragraph in `before/signing-a-claim.md`, and a
  clause in `SKILL.md`'s Commands. Veto it there if wrong.
- The reading's fifth bullet says a stipulation is `?+` only when
  evidence closes it. The field ledger also uses `?+` where the owner's
  ruling is the closing event (its SHADERS), and the two held questions
  filed here do the same. HELD's bullets cover both; the plan's wording of
  bullet two does not say it outright.
- Pre-existing, untouched: the scan `[A-Z_][?+]` misses a label that ends
  in a digit (`V2?`).
- For wave 2: OPEN_WORD's "standing recommendation" for `+` now sits
  beside "stipulation". I coined "held open question" for the compounds in
  OPEN_WORD's note; the tally unit may prefer another phrase.

## Final report

Checks, from the repo root, against a baseline taken before the first edit
(`trash/compound-sigils/`): `llm.kb-validate` 892 files, 0 errors;
`llm-claims-kb-graph` on `notation.kb` acyclic, no new dangling `why:`;
`llm-claims-kb-mentions` and `llm-kb/bin/llm.kb-validate-links` identical
to baseline (33 tokens, 44 files); ownership census identical.

Results, under `llm-claims/claims.kb/design.claims.kb/notation.kb/`:
`a-signed-claim-is-a-stipulation-or-it-is-open.md` (the ruling),
`a-held-answer-takes-a-compound-mark.md` (the reading), and the open
`is-an-unchecked-fact-bare-or-held.md`, `which-glyph-leads-a-compound-mark.md`,
`how-is-a-declined-alternative-marked.md`. `notation.md` gained two
`ontology:` words and one `non-claim-tokens:` entry. The manual:
`llm-claims/SKILL.md` and the two `skill.kb/must-read.kb/` entries.

Deviation from the brief: the Commands clause in `SKILL.md`, above.

---
managed-by: Skill(llm-subtask)
status: open
---

# Compound sigils: an open question with a held answer

**Priority:** High -- one ledger already uses the marks, ahead of the skill
**Complexity:** Medium -- one ruling to file, then every surface that reads a sigil
**Context:** 2026-12-03, a session in
`~/repo/github.com/bukzor.sandbox/sandbox-repo.kb/github.com/bukzor-sandbox/bukzor-tea.git`,
working its ledger `docs/dev/claims.kb/generalized-mvc.md` with the owner. That
file is the field instance: its header defines the marks, and its commits of
that day, from "derivations and checkable facts go bare" onward, show each
re-marking with its reason.

## Problem Statement

The four marks say who stands behind a claim. They cannot say "someone holds
this, and it is still awaiting settlement". An agent with a hypothesis, an
estimate or a verdict therefore signs it `+`, and it then reads as decided. In
the field session this was true of seven of 43 `+` claims, and once of
a `!`: the owner approved adding an argument to the ledger, and the agent signed
the argument with the owner's name.

## The ruling

> [!@bukzor] 2026-12-03, sensatim, in three messages of that session:
>
> - "ideally, i think all the + (and !) are stipulations"
> - "how about we mark temporary-stipulation, hypotheses, judgements, verdicts
>   as ?+ ?! they are items that are 'open' in the sense that they may close?"
> - "to me it's odd but not inaccurate to classify testimony as stipulation --
>   it's believed only because i say so."

> [!DRAFT] agent-authored 2026-12-03, vetoable: the agent's reading, which the
> owner asked to have applied to the field ledger.

- `+` and `!` sign a stipulation: a claim made true by its signer's act (a
  goal, a definition, a rule, a choice, a plan, an acceptance criterion). The
  owner's testimony about their own state counts.
- `?+` and `?!` sign an open question together with the answer its holder works
  from, the agent's or the owner's. The text names what would close it, which
  is the rule `?` already carries.
- `?` alone is then an open question nobody holds an answer to.
- Bare narrows to "settled by what is on the page": the claims it cites, or a
  certified check. A fact recalled and not yet checked is `?+`.
- A stipulation is temporary, and takes `?+`, only when evidence would close
  it. One that a later decision would merely replace is a plain `+`, since
  every `+` already stands until vetoed.

## Current Situation

The notation's own design already leans this way: see
`claims.kb/design.claims.kb/notation.kb/stipulation-is-a-legal-stop.md` and
`a-warrant-is-a-discharged-stipulation.md`. Against it stand the texts that
teach `+` for any agent judgment:

- `SKILL.md`'s Core block. Its worked example, `MULTIBYTE+`, signs an induction
  from three samples, which under the ruling is `?+`. The block is shared
  verbatim with the owner's claude.ai preferences.
- `skill.kb/must-read.kb/when/you-notice-an-underdetermined-choice.md` and
  `before/signing-a-claim.md`. The first already says "a `+` is a finished
  claim, not an IOU"; the compound is what makes that true.

Claims in `notation.kb/` that the ruling touches, each to be reconciled and
none to be silently contradicted:

- `the-sigil-signs-the-judge.md`, `agent-fiat-gets-its-own-sigil.md`,
  `an-agent-claim-stands-on-its-own-merit.md` (PLUS_DUTY)
- `an-open-question-needs-no-new-mark.md`, which this may revise
- `open-names-only-the-question-mark.md` (OPEN_WORD, the owner's, one day
  older): the owner's words above call the new marks open
- `how-should-judge-verdict-standing-be-represented-long-term.md` (GRAIN,
  open): possibly the same question at a coarser grain

## Handoffs

All units accepted 2026-12-03 (coordinator, session 29047d18). Commits
5422aca..87ac03d; the handoff files are in git history. Two steps and one
success criterion remain, below.

- Wave 1, in parallel:
  - [x] `2026-12-03-000-Compound-sigils--an-open-question-with-a-held-answer.kb/2026-12-03-000-ruling-and-notation.md` -- steps 1 to 3 below
        (cf9fffa; claims `STIP_OR_OPEN`, the owner's, and `HELD`, the agent's)
  - [x] `2026-12-03-000-Compound-sigils--an-open-question-with-a-held-answer.kb/2026-12-03-001-file-form.md` -- step 4 (f8461c9;
        `standing: open` plus `holder:`. No chat-to-files parser exists, so
        none was extended)
- Wave 2, after the ruling's wording exists:
  - [x] `2026-12-03-000-Compound-sigils--an-open-question-with-a-held-answer.kb/2026-12-03-002-tally-and-legends.md` -- step 5, and the
        legends in the library (6489d28; its own tally line, and the
        owner is asked only when their ruling is what closes it)
- Not delegated: the fleet sweep (step 6) waits for the owner to pick a
  slice; step 7 is the owner's.

## Implementation Steps

- [x] File the ruling in `claims.kb/design.claims.kb/notation.kb/`, the
      owner's words as `standing: user` and the reading above as the agent's,
      and reconcile the claims listed under Current Situation
- [x] `SKILL.md`: the Core block's sigil sentence and example, the Sigils
      section, and the scan `grep -nE '[A-Z_][?+]'`
- [x] The two `must-read.kb/` entries named above
- [x] `llm-claims-kb`: a way for the file form to say who holds an open claim
      (`jsonschema/claim.jsonschema.yaml`, the mapping table in its
      `SKILL.md`), then `ledger.py`, `flatten.py`, `grounding.py`, `dot.py` and
      their tests. `grounding` should read a held open claim as a judge short
      of ground, as it reads `open` today
- [x] `review-open-questions`: where a held open claim falls in its tally,
      between an open question and a standing recommendation
- [ ] Sweep the fleet's ledgers for `+` claims that are not stipulations, most
      re-marked first. This is large; propose a slice before starting
- [ ] USER: re-paste the Core block into claude.ai preferences once it changes

## Open Questions

Ruled 2026-12-04, in `claims.kb/design.claims.kb/notation.kb/`: a fact we
want checked carries a `?`; a declined alternative is struck or deleted;
the `?` leads, held by the owner without a principle. The claims: `is-an-unchecked-fact-bare-or-held.md`,
`which-glyph-leads-a-compound-mark.md`,
`how-is-a-declined-alternative-marked.md`. As first written:


- Does bare narrow as the reading says? In the field ledger this moved ten
  unchecked facts about published systems to `?+`. The other reading keeps
  bare for anything checkable in principle, and leaves `?+` to judgments.
- The order of the glyphs. `?+` reads "open, agent's" and keeps every existing
  scan for `?` working. `+?` was not considered.
- One claim was hard to place: a described alternative the design declined
  (the field ledger's BASIS_THIN_BRIDGED). It was marked `?+` as an untested
  hypothesis that will probably never close.

## Success Criteria

- [ ] The field ledger's header needs no definition of its own, because the
      skill supplies it. The skill now supplies it (ruled 2026-12-04);
      dropping the header's definition is the tea coordinator's edit
- [x] `llm-claims-kb-flatten` and `llm-claims-kb-grounding` round-trip a
      ledger that carries held open claims of both holders
- [x] The notation's own design ledger passes its sweep with the new claims
      filed

---
managed-by: Skill(llm-subtask)
status: not-started
---

# Redefine the sigils as abbreviations of the explicit form

**Priority:** Medium -- nothing is broken; the marks work as they are
**Complexity:** High -- it changes what every mark in every ledger means
**Context:** 2026-12-04, session 29047d18. The owner asked what reasoning the
marks represent, apart from any representation, and then proposed a notation
that writes that structure out. Pending the owner's further consideration: do
not start without a ruling.

## Problem Statement

The marks `!`, `+`, `?`, `?+`, `?!` and bare are defined in prose, each by
who stands behind a claim. The theory `structure`
(`../../claims.kb/design.claims.kb/structure.md`) says a claim has three
independent coordinates: its court, its closing event, and who holds a
working answer. Each mark is a lossy projection of the three. The proposal
is to define each mark as an abbreviation with one exact expansion, so that
the notation has a formal meaning and extends to any number of parties.

## Where it is written down

- The structure: `../../claims.kb/design.claims.kb/structure.kb/`, of which
  `the-structure-is-truth-maintenance-with-typed-closure.md` is the summary.
- The explicit form, with the owner's proposal quoted:
  `../../claims.kb/design.claims.kb/notation.kb/explicit-form.md`.
- The abbreviation table:
  `defaults-and-abbreviations-recover-the-short-form.md` in the `explicit-form.kb/`
  beside it.

## To consider before any change

- [ ] The owner, 2026-12-04: the explicit form is a design tool, to stay
      under the design ledger and to be pivoted into a model of in-memory
      objects or messages. So it is not a candidate notation, and this todo's
      end state changes: each form is defined as a mapping from that model
      (`2026-12-04-002-Factor-a-reasoning-foundation-out-from-under-llm-claims.md`)
- [ ] First: reconcile `structure` with the fleet's own theory of standing,
      `../../../docs/dev/claims.kb/strata.claims.kb/standing.kb/`, which the
      session that wrote `structure` did not survey. That theory is older,
      partly the owner's, and mechanized (`docs/dev/design-incubators/engine_tower`).
      Two collisions seen on a first look, neither examined: `STATUS`, the
      owner's, orders status as a poset with a fibered top, where `structure`
      declines any single scale; `ASSESSOR`, the owner's, makes parties and
      checkers one sort, where `structure` gives them different courts. Also
      `COURTS` in `strata.claims.kb/fleet.kb/` and `VENUE` in
      `design.claims.kb/principles.kb/` already use "court", for a judge
      ordered by cost
- [ ] The owner rules on the explicit form and on the table, or amends them
- [ ] `+` changes sense. Today it is the agent's stipulation. In the table it
      is an act in the owner's court, closed by the writer under delegation.
      Check that against `HELD` and `STIP_OR_OPEN` in `notation.kb/`
- [ ] A pending claim must name its court (`X?{check}`, `X?{bukzor}`). Every
      existing `?` lacks one; decide how they migrate
- [ ] A line with no marker and no arrows becomes a finding. The owner
      ruled 2026-12-04 that a fact we want checked carries a `?`
      (`is-an-unchecked-fact-bare-or-held.md` in `notation.kb/`); a fact
      nobody wants checked stays bare, so this finding is too strong as
      written
- [ ] The five open claims in `structure.kb/`, of which
      `how-do-several-parties-share-a-court.md` bears most on the syntax
- [ ] The file form: `standing:` and `holder:` in `llm-claims-kb` would
      become `court:`, `closed:` and `adopted:`, or stay as a projection
- [ ] The Core block is shared with the owner's claude.ai preferences

## Success Criteria

- [ ] Every mark the manual teaches has one expansion into the explicit
      form, stated in `notation.kb/`
- [ ] One real ledger round-trips between the short and the explicit form

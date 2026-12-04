---
managed-by: Skill(llm-subtask)
status: not-started
---

# Factor a reasoning foundation out from under llm-claims

**Priority:** Medium
**Complexity:** High -- a new skill beneath several existing ones
**Context:** 2026-12-04, session 29047d18 (`llm-claims-structure`). The owner
asked whether, after `review-open-questions` is folded in, a factorization
exists that should be done. Pictured by the owner; not ruled.

## What the owner pictured

> [!@bukzor] 2026-12-04, 29047d18
> i was picturing a new /llm-reasoning skill that underlies and/or motivates
> the others.
> But I was also picturing a teeny skill that contains llm-claims "core" and
> little else.

On why a foundation earns a skill of its own, against the agent's objection
that nobody loads the reasoning without a form:

> [!@bukzor] 2026-12-04, 29047d18
> Doesn't this also imply llm-kb shouldn't exist? "Nobody ever loads kb
> without content."
> What makes llm-kb useful is that it's a foundation that many things can
> build on, to many-varied result, and improvements to llm-kb affect all such
> uses positively (if done well).

On the explicit form:

> [!@bukzor] 2026-12-04, 29047d18
> This was originally only intended as a cognitive tool for design,
> formalization. And I suspect it should stay that way, tucked under
> claims.kb/design somewhere. I'll probably pivot it to discuss structures of
> (notionally) in-memory objects or messages, rather than a particular
> serialization thereof. Then use it as a fundament in the design of
> llm-claims, llm-claims-kb, serving as an aid to consistency.

## The agent's reading

> [!DRAFT] agent-authored 2026-12-04, vetoable. This replaces a first reading
> of the same day that accepted both of the owner's pictures; the owner asked
> for a check against agreement, and it did not survive.

**The rule**, now filed in the fleet ledger as `SHARED_NEED` (ratified by the owner
2026-12-04) with the owner's corollary `OCCASION_SPLIT`, both in
`docs/dev/claims.kb/design.claims.kb/authorship.kb/`. A skill's `SKILL.md` holds what every one of its
loading occasions needs, and nothing else; whatever only some occasions need
is a file gated by an occasion. Two bodies of text are two skills when their
loading occasions share nothing. Overweight is then measurable: the share of
`SKILL.md` that the median load does not use.

It restates, for skills, the package rules of Martin: what is used together
is packaged together, what changes together is packaged together, and a
dependency points at what is more stable.

**What would refute it:** a skill whose occasions share nothing and which is
still better kept whole, or two skills sharing most of their need which are
still better kept apart.

**Applied:**

- `llm-claims` is overweight. Its occasions share the Core block and how to
  read a mark, about 600 words; `SKILL.md` is 1780. The repair is gating:
  Theories (430), Commands (177), Commentary (102) and the long form of the
  stipulation rule move behind occasions.
- The teeny core is that same skill, slimmed. A second skill would carry the
  same loading occasion as the first, which the rule forbids.
- No foundation skill for the reasoning yet. Every dependent the first
  reading listed in fact loads a form: there are two forms and they are
  near-isomorphic. `llm-kb` passes the same test because its dependents are
  many and load without one another. The reasoning is also the least stable
  thing here: two unreconciled accounts and five open questions.
- What the foundation was wanted for, consistency across forms, is bought
  more cheaply by the owner's own second idea: one object model in the
  design ledger, and each form's mapping table checked against it. That is
  cold text; no agent loads it to do work.
- `review-open-questions` folds in: its occasions need the marks.
- By the same rule `llm-claims` and `llm-claims-kb` are one skill, since
  maintaining a ledger directory needs everything reading one does. The
  owner ruled on the boundary between them on 2026-12-03 and not on whether
  there should be two; noted, not proposed.

**Unmeasured:** the 600-word figure is the agent's estimate from the section
sizes. The real figure is in past sessions: which sections each load of the
skill went on to use.

## Before any of it

- [ ] One account of the reasoning. `structure`
      (`../../claims.kb/design.claims.kb/structure.md`) and the fleet's
      `standing` theory (`../../../docs/dev/claims.kb/strata.claims.kb/standing.kb/`)
      are two, unreconciled
- [ ] The owner pivots the explicit form into an object model: in-memory
      structures or messages. It then belongs with `structure`, since it is
      no longer a notation, and each form is defined as a mapping from it
- [ ] Rule on `2026-12-04-001-Fold-review-open-questions-into-llm-claims.md`:
      under this factoring the review sweep lands in the foundation, not in
      `llm-claims`

## Load cost

Verified 2026-12-04: one response may carry several Skill calls, and all of
them load in that turn. So a dependency costs tokens and no extra round
trip, provided the agent knows the whole set before it loads anything. The
descriptions are the only text in context at that moment, so each
description would name what it builds on, already flattened.

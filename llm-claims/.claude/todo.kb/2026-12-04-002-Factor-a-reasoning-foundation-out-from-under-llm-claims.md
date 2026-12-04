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

> [!DRAFT] agent-authored 2026-12-04, vetoable

Three layers, each a skill:

- **A foundation** (`llm-reasoning`, the owner's working name): what closes a
  claim, what a claim stands on, who may settle what, and the procedures
  over that: signing, retracting, the review sweep, what each quality pass
  looks for. No marks and no files.
- **A teeny `llm-claims`**: the chat form. The Core block and what it takes to
  read the marks, as a mapping from the foundation.
- **`llm-claims-kb`**: the file form, mapped from the foundation and no longer
  from the chat marks.

The test for a foundation is fan-in, the owner's `llm-kb` argument: who builds
on it. Candidates here: `llm-claims`, `llm-claims-kb`, the review sweep,
`formalize`, `deformalize`, `llm-design-kb`, `llm-discourse-graph`.

A second, independent factor: theories, ontologies and who may say a
stipulated word. It is optional in use, depends on claims one way only, has
its own law (`ownership` in the design ledger) and tooling, and is the
largest section of `SKILL.md` outside the Core block (430 words of 1780).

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

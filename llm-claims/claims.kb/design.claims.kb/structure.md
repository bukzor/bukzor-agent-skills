---
label: STRUCTURE
standing: agent
why:
  - stance.md
  - purpose.md
ontology:
  - court
  - delegation
  - working answer
non-claim-tokens:
  - DRAFT
  - CLAIM3
  - KEYBOARD_PROBLEM
  - CHECK_BY_REPLAY
  - SHADERS
  - MACHINE_CONF
  - REPLAY_TRACE
  - PURE_STEP
  - KERNEL_ORACLE
  - FORMAL_PROOF
  - LIVENESS
  - BASIS_FIT
stale-when: a ledger whose claims cannot each be assigned one court -- a claim in force that no derivation, check or act closed
---

# structure -- the reasoning a ledger records

> [!@bukzor] 2026-12-04, 29047d18
> i'm not asking about "the sigil system" per se
> but the systematic reasoning that it's meant to represent
> i'm uninterested in discussions of the representation -- that's entirely malleable
> my intent is to fit the representation to the *inherent* structure

> [!DRAFT] 2026-12-04, 29047d18; vetoable

A ledger records a dependency network of claims in which every claim is
closed by exactly one kind of event: a derivation, a check, or a party's
act. Reasoning is bookkeeping over the log of those events: which have
happened, by whom, and what rests on what. This theory states that
structure with no notation in it, so that a notation can be judged by
how faithfully it projects the structure.

Each claim has three independent coordinates:

| Coordinate | Values |
|---|---|
| its court | derivation, a check, or the act of a named party |
| its closing event | the event that closed it; none while it is pending |
| its working answer | the parties who proceed on an answer while it is pending |

`structure.kb/` holds the laws, the identification they add up to, the
questions they leave open, and one notation that writes the coordinates
out in full.

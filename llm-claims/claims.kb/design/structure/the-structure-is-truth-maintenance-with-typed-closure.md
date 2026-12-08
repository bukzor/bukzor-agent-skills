---
label: TMS
standing: open
holder: agent
why:
  - a-claim-stands-on-the-closing-events-beneath-it.md
  - a-working-answer-closes-nothing.md
  - an-act-may-be-delegated-and-appealed.md
  - a-check-closes-until-its-world-moves.md
  - derivation-is-the-court-when-no-choice-remains.md
---

# The structure is truth maintenance with typed closure

> [!DRAFT] 2026-12-04, 29047d18; vetoable

The structure is a truth-maintenance system (Doyle 1979; de Kleer
1986) with one refinement: each assumption is typed by what can close
it.

- **The things:** claims; support between them; closing events.
- **The operations:** close a claim by its court's event; withdraw an
  event; proceed on a working answer; delegate an act.
- **What must hold:** `COURT`, `RESIDUE`, `GROUND`, `WORKING_ANSWER`,
  `JURISDICTION`, `EXPIRY`.
- **Smallest example:** the one under `GROUND`.
- **Stale when:** a ledger needs an operation that is none of the four.

Candidates tried, and what killed each:

- *Degrees of belief.* No operation takes or yields a number, and an
  act has no probability.
- *Attack-based argumentation.* There is no attack relation;
  contesting a claim reopens it, and no second claim defeats it.
- *One ordered scale of standing.* See `COURT`.
- *A static axiomatic theory.* It fits any one snapshot and has no
  withdrawal, no pending claim and no second party.

What would close this: the laws mechanized and run over a real
ledger's history, with every state the ledger passed through
reproduced.

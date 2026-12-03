# Smoothing

A ledger whose claims each pass their own checks can still fail to follow as a
graph: a premise that says what only its dependent needs, a rule under the
wrong parent, two siblings with one conclusion. Smoothing walks the graph of
arrows, judges each claim in its place, and adjusts claims and arrows until a
walk changes nothing ([SMOOTHING]).

> [!DRAFT] agent-authored 2026-11-25, vetoable: what each direction catches,
> and the stopping rule.

## Before walking

Run the sweep ([SWEEP]); its findings are input to the walk. Read all of the
ledger before changing any of it: each question below reads a claim's context,
and the context is the whole graph.

## The walk

Top-down from the outermost theory, then bottom-up from the leaves. At each
claim, ask:

- **Its theory.** Does it say only words its theory may ([CONFINEMENT])?
- **Its arrows.** Does it cite every premise it follows from, and does each
  premise it cites support it ([COROLLARIES])?
- **Its siblings.** Does a sibling already hold its conclusion, or contradict
  it ([ONE_HOME])?
- **The rulings it records.** Does it keep every qualifier of the owner's
  words ([RULING_FIDELITY])?

Each direction catches what the other misses. Going down, a claim is read
against premises already settled: a claim its parent does not support, or one
carrying detail a lower claim should hold. Going up, a claim is read against
what rests on it: a premise its dependents lean on for something it does not
say, or a dependent restating its premise.

A finding's meaning and repair are the cited pass's. In graph terms, a repair
rewords, splits, merges, moves, cuts, or creates a claim, or adds, drops, or
retargets an arrow. A cut also checks for losses: whatever it removed is still
stated somewhere, or was meant to go.

## When to stop

Walk again until a walk changes nothing. After the first full walk, only a
claim whose context changed needs judging again: the claim itself, a premise,
a dependent, a sibling, or its theory's ontology. Nothing else feeds the four
questions. Each later walk therefore covers that frontier only, in both
directions, and the pass is done when the frontier is empty.

- **Oscillation.** A change that undoes an earlier walk's change is a tie
  between two passes. Stop changing that claim and put the choice to the
  owner.
- **No cap.** A walk limit would stop on a ledger known to be rough and say
  nothing about it. If the sitting ends first, record the frontier for the next
  session to resume from.

Run the sweep again after the last walk.

[SMOOTHING]: ../../../docs/dev/claims.kb/design.claims.kb/authorship.kb/smoothing-is-a-quality-pass.md
[SWEEP]: ../procedures.kb/run-quality-passes.md
[CONFINEMENT]: confinement.md
[COROLLARIES]: corollaries.md
[ONE_HOME]: ../../../docs/dev/claims.kb/design.claims.kb/principles.kb/one-home.md
[RULING_FIDELITY]: ruling-fidelity.md

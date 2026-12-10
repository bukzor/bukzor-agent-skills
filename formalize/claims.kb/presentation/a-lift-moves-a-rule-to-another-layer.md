---
label: MOVE_LIFT
standing: agent
why:
  - a-move-is-tried-and-what-breaks-is-named.md
---

# A lift, or a lowering, moves a rule to another layer

A layer is a level of concern: a shared thing, and what is built on it. A
rule is moved to the layer that can express it most simply: lowered into
the shared layer, or lifted out of it to what is built on top. Above the
layer it leaves, the rule is gone, and what that layer owes the moved rule
is stated once, as an equivalence between the layers. Its cost is that
equivalence, which must be proved or tested.

Example, bukzor-tea at `9c8f86e`: each call to a service restated the rule
of three attempts. Lowered, it is stated once in the client every call
passes through
(`measure/test/examples/moves/lift-or-lower/lower-good-retries/`).

> [!@bukzor] 2026-12-10, session `simple-f11n`, of a formal statement and
> its implementation: "those are (meant to be) two representations of \"the
> same\" layer."

> [!DRAFT] agent-authored 2026-12-10, `simple-f11n`, vetoable: the layer as
> a level of concern, the example above, and the case below.

So a rule that leaves the formal statement and stays in the implementation
has changed no layer. In bukzor-tea at `a4e53a3`, reading each dense source
before every event left the formal definition and stayed in the host
(`python/docs/dev/claims.kb/design/architecture/the-fast-layer-is-proven-equal.md`,
unit 063). What changed was what the layer promises: a source became the
stream of all its events, of which a host may leave out those no
subscription could tell were left out. The reading was something that
promise never needed, and it remains as a detail of one representation,
shown equal to the other.

---
label: MOVE_LIFT
standing: agent
why:
  - a-move-is-tried-and-what-breaks-is-named.md
---

# A lift, or a lowering, moves a rule to another layer

A rule is moved to the layer that can express it most simply. Above the
layer it leaves, the rule is gone, and what that layer owes the moved rule
is stated once, as an equivalence between the layers. Its cost is that
equivalence, which must be proved or tested.

Example, bukzor-tea at `a4e53a3`: reading each dense source before every event was moved out
of the formal layer and into the host, as a fast layer. In the formal
layer a source is the stream of all its events, and thinning proves the
host's reading equal to that stream for the subscriptions it can serve
(`python/docs/dev/claims.kb/design/architecture/the-fast-layer-is-proven-equal.md`,
unit 063).

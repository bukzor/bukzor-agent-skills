---
label: MOVE_FOLD
standing: agent
why:
  - a-move-is-tried-and-what-breaks-is-named.md
  - ../design/run/unify-at-equal-cost.md
---

# A fold makes two kinds one

Two kinds that look alike are put under one type. Every rule that
distinguished them goes, along with each rule that related them. Its cost
is any case where the two must still be told apart: if one kind is left
doing two jobs, the fold is undone (MOVE_CUT).

Example, bukzor-tea at `a4e53a3`: a program's first turn is folded into an ordinary event.
`init` causes nothing, and a program that acts at its start holds
`Each(Started)`. A second step function for the first turn, and every
rule naming it, went
(`python/docs/dev/claims.kb/design/architecture/starting-is-an-event.md`).

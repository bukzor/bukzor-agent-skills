---
label: MOVE_RESTRICT
standing: agent
why:
  - a-move-is-tried-and-what-breaks-is-named.md
---

# Restricting a kind leaves a rule nothing to say

A kind is narrowed until the cases a rule distinguishes no longer occur,
and the rule goes. Its cost is what the narrowed-away cases served.

Example, bukzor-tea at `a4e53a3`, being probed and not yet taken: three equalities (`==` with
hashing, `==` with sequences as sequences, and the wire's `same`) cross
at `True` and `1`, and at a tuple and a list. Compare every value as the
wire writes it, and the rules saying which equality holds where have
nothing to say
(`python/.claude/rationalize.kb/2026-12-08-064-one-equality-and-sources-as-values.md`).
A second, open: `Each` never giving a placed event would remove the
`object` exception, at the cost of a catch-all
(`python/docs/dev/claims.kb/design/architecture/each-gives-no-placed-event.md`).

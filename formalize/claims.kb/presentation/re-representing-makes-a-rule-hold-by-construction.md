---
label: MOVE_REPRESENT
standing: agent
why:
  - a-move-is-tried-and-what-breaks-is-named.md
  - a-cross-cutting-rule-is-eliminated-or-localized.md
---

# Re-representing makes a rule hold by construction

The things are kept and their encoding is changed, so that the rule is
true of every value the encoding can write. A type that carries a bound is
one such encoding, for the type checker. A data shape is another. Its cost
is what the old encoding said directly, and whatever must now be asserted
because the new one's types cannot say it.

Example, bukzor-tea at `a4e53a3`: places were two classes, `First` and `Second`. They became
indexes, `Placed(i, value)`, and the law of composition became one rule,
flattening: a row that holds a row is the row of all the parts, its
indexes renumbered. The price: the type checker knows each place exactly
only for small rows, and the run asserts the rest
(`python/.claude/rationalize.md`, item 22; unit 066).

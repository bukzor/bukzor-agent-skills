---
label: GLYPH_ORDER
standing: open
holder: user
why:
  - a-held-answer-takes-a-compound-mark.md
  - a-signed-claim-is-a-stipulation-or-it-is-open.md
  - agent-fiat-gets-its-own-sigil.md
---

# Which Glyph Leads a Compound Mark?

> [!@bukzor] 2026-12-04, 29047d18
> I think the leading ? reads better? I don't have a principled way to decide
> this.

> [!DRAFT] 2026-12-04, 29047d18; vetoable

The `?` leads: `XY?+`, `XY?!`. The owner works from this answer and gave
it as a preference with no principle behind it, so it is held by the
owner and still open. The manual and every ledger that uses the marks
already write it this way.

Two reasons the agent offers for it:

- `?+` reads "open, the agent's", and the open half comes first because
  it is the half every policy acts on.
- The scan agent-fiat-gets-its-own-sigil.md names,
  `grep -nE '[A-Z_][?+]'`, finds `XY?+` and `XY?!` unchanged. Written the
  other way it would find `XY+?` and miss `XY!?`.

`+?` and `!?` would read "signed, and in question", which may suit a
stipulation its signer has come to doubt. No ledger has needed that.

What would close this: the owner's ruling, on these reasons or others.

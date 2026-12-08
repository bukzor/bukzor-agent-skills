---
label: ELIMINATE_OR_LOCALIZE
standing: agent
why:
  - a-change-of-presentation-keeps-the-meaning.md
  - ../design/purpose/find-the-minimal-basis.md
---

# A cross-cutting rule is eliminated, or else localized

A cross-cutting rule is removed in one of two degrees:

- *eliminated*: some presentation makes it hold by construction, and it is
  no longer stated anywhere;
- *localized*: it is stated once, and each other statement of it is
  derived from that one.

Prefer elimination to localization, and localization to a rule restated
in several places.

Checking a rule at run time or by a type checker is a third outcome,
below both. The rule still binds an author, and the check only reports
breaking it. A design that checks a rule which some presentation would
eliminate has paid for the check and kept the rule.

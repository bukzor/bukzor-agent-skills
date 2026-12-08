---
label: SEAM
standing: agent
why:
  - a-cross-cutting-rule-is-eliminated-or-localized.md
  - a-move-is-tried-and-what-breaks-is-named.md
---

# A rule that no move eliminates names its seam

When every move tried leaves a cross-cutting rule standing, say which two
needs the rule is the seam between. Each move that would eliminate the
rule drops one of the two needs. Naming them turns "we could not simplify
it" into a reason a reader can check. Then localize the rule.

Example: in bukzor-tea, an event in no place reaches every part of a
composite. That is the seam between two kinds of routing, and both are
needed:

- by class: subscriptions, by which one key reaches two parts;
- by address: places, by which a result returns to the part that caused
  it.

Each fold drops one of them:

- address alone: every shared event needs a copy someone writes;
- class alone: two identical parts cannot be told apart.

(bukzor-tea `python/docs/dev/claims.kb/design/architecture/a-composite-is-a-machine.md`,
at `a4e53a3`.)

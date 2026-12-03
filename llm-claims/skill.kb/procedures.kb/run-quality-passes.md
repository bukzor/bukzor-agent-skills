# Run Quality Passes

> [!DRAFT] agent-authored 2026-12-03, vetoable

Sweep a ledger, in a chat or in a file, with urgency tiers. Skip a pass only
when its applicability condition doesn't match.

## Tier 1 -- blocking

Re-run until passing. Failure stops downstream tiers.

| Pass | Applies when |
|---|---|
| `../quality-passes.kb/graph-health.md` | a claim added, relabeled, or retracted, or an arrow changed |

## Tier 2 -- required when applicable

Findings addressed, not deferred.

| Pass | Applies when |
|---|---|
| `../quality-passes.kb/confinement.md` | an ontology written, or a claim written under or moved between theories |
| `../quality-passes.kb/ruling-fidelity.md` | a touched claim records a ruling |
| `../quality-passes.kb/standing-honesty.md` | a sigil written or changed |
| `../quality-passes.kb/corollaries.md` | a claim follows from others, or a bloat finding would strip one |

## Completion

1. Every Tier 1 pass passes.
2. Every applicable Tier 2 pass asked and findings recovered.

Smoothing, the walk over the whole ledger, is no tier of this sweep: it runs
at consolidation (`../quality-passes.md`).

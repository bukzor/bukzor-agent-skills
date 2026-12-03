# Claim Freshness

> [!DRAFT] agent-authored 2026-12-03, vetoable

A ledger describes things that move: code, a build, another ledger. A
claim true when written goes stale when its subject moves, and nothing on
its line shows it.

Read the ledger against what it describes. Run each check a claim names
(`-- certified(CHECK)`). Open the code and the ledgers the claims cite.
Look hardest at what was written about the future or about an absence: a
`(todo)`, a plan, a gap, an open question.

- **A gap since filled**, or a `(todo)` since built. Restate the claim in
  the present and drop the `(todo)`.
- **A plan the build diverged from.** Restate the claim as what was
  built. Where the plan is still wanted, it stays `(todo)` and says how
  the build differs.
- **A question since settled.** A check that now decides a claim
  certifies it, and it goes bare.
- **A check that now fails.** The claim it certified is open again, `?`,
  and what rests on it is swept
  (`../must-read.kb/after/retracting-a-claim.md`).

Each repair is a revision like any other
(`../must-read.kb/before/changing-a-claim.md`).

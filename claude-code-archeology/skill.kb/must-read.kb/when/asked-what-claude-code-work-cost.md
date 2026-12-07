# When asked what Claude Code work cost

The `claude-tokens*` tools cost sessions and estimate tasks.

> [!DRAFT] agent-authored 2026-09-16, vetoable.

`claude-tokens | claude-tokens-cost` writes one costed row per API
request. `claude-tokens-wire` reads the same calls off a mitmproxy
capture instead -- same schema, and it sees ~11% more requests than any
transcript does. `-histogram` groups them; `-params` fits the estimator
constants.

Dedupe on `(requestId, message.id)` is load-bearing, and is why these
totals can be added up at all: the CLI writes one record per content
block, each repeating that response's whole `usage`.

What the numbers mean -- the pricing multipliers, what the corpus cost,
how to estimate a task before running it -- is a body of findings with
its own standing, kept as a claim ledger rather than restated here:
`~/.claude/docs/dev/claims.kb/attention-costs.md`.

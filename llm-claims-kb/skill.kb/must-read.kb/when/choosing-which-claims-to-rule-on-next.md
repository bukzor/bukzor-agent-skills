# When choosing which claims to rule on next

The grounding tool orders a ledger by how weakly each claim reaches the owner's word.

Purpose: find the claims whose chain to the owner's word is weakest,
weighted by how much rests on them -- the order the ledger's own `why:`
graph implies for review, whenever review comes. A quoted chat is not a ground here; only a
`standing: user` claim is, or a bare claim with a `verify:` check.

```bash
llm-claims-kb-grounding <name>.claims.kb          # one JSON record per claim, weakest first
bin/llm-claims-kb-grounding <name>.claims.kb          # the same, as a table
bin/llm-claims-kb-grounding --json <name>.claims.kb   # the raw records, via the wrapper
```

A claim's `effective` standing is the fold over its `why:` graph, read
the way `Skill(llm-claims)` reads a derivation (SIGNATURE). The fold
stops at ground -- the owner's word (`user`), or a check (`certified`:
`bare` with `verify:`) -- and passes through a bare claim that only
follows from its premises. Anything else it meets is a judge short of
ground: `agent`, `open` (held or not: a held
answer grounds nothing), `struck` (a
`verdict:`), `hidden` (bare, unchecked, resting on nothing), or
`dangling` (a `why:` naming no file). A claim is as weak as the weakest
judge it meets, however many owner rulings it also cites; a shortest
path to a user claim is not the measure. A citation into another
ledger is followed and the claim read there, so an import is graded by
what it rests on, not by where it lives.

Each record carries `id`, `label`, `standing`, `holder`, theory, `effective`,
`is_judge` (the claim itself is the judge its dependents rest on),
`weakest` (labels of the nearest judges beneath it; a ruling on each
is what would ground it), `rests_on_it` (transitive dependents in this
ledger), the `user_grounds` it reaches, and how many priors are
`foreign` (a file outside this ledger) or `dangling`. Order is judges
first, then claims weak through an ancestor, then the grounded, each
group most-depended-on first -- so the head of the output is where a
ruling, whenever one comes, carries the most, and its `rests_on_it`
is how much.

A ledger that signs its derivations `+` reads as fiat all the way up:
every claim is its own judge, and no ruling grounds another. That is
the notation's reading, not the tool's -- a derivation goes bare.

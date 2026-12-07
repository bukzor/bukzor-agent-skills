# When a claims directory may be a discourse graph

A directory named `claims.kb/` is met, and it may be a ledger or a discourse graph.

`Skill(llm-discourse-graph)` also keeps claims in files: a bare
`claims.kb/` beside `questions.kb/`, `sources.kb/`, and two more --
five node types tracking belief across a project. This skill is one
node type deep and standing-first: `label:` and `standing:` in every
file, `why:` arrows, a claim file naming every collection. Meeting a
claims directory, tell them apart by shape, not name: sibling node-type
collections mean the discourse graph; frontmatter standing and a `.md`
beside every `.kb/` mean a ledger. A bare name is no evidence either
way -- a ledger nested in a scope that supplies its subject is bare
`claims.md` + `claims.kb/` too.

One equivalence carries in both directions: a struck label -- on disk,
`verdict:` present -- and the discourse graph's `live: false` say the
same thing, that the claim is no longer in force. Neither says it was
wrong. The graph needs a second field because its `status:` is
truth-valued, so without `live:` retiring a claim would mean calling it
`retracted`; a ledger's `standing:` names the judge rather than the
truth, so retirement costs only a word -- `retired` where nothing
replaced the claim, `superseded` where something did. What does not
translate is the graph's `superseded-by:`, which names the successor in
a field; a ledger names it in the body, and the successor's label is
what `grep` finds.

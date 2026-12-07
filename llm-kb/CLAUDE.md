# llm-kb

`claims.kb/design.claims.kb/` is a claim ledger in the file form,
`Skill(llm-claims-kb)`: one claim per file, `label:` and `standing:` in
frontmatter, `design.claims.md` the entry point. It holds what is
committed-but-contestable and what is still open about the kb pattern
itself.

Its two neighbours divide the rest: `migrations.kb/` records a
transformation with a scope and a status; `SKILL.md` and `docs/dev/`
state the settled pattern to a reader who wants to use it.

## Methodology kb (self-applied)

`docs/dev/` contains pre-distilled methodology this skill applies to itself:

- `procedures.kb/` -- step-by-step methods for recurring kb tasks
- `case-studies.kb/` -- narratives from instructive failures
- `concepts.kb/` -- structured definitions of recurring terms

`ls -RF docs/dev/procedures.kb/` lists procedures by task-shaped filename
(`post-mortem.md`, not `error-recovery-method.md`). Load one when its task
matches the user's request. Cross-referenced sibling collections
(`failure-modes.kb/`, `principles.kb/`, `glossary.kb/`) are seeded by
procedures as they're run; consult those when procedure files reference them.

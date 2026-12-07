# Before running a link sweep

Read when `llm.kb-validate-links` is about to run with `--lax`, or when interpreting what it nominates or checks.

> [!DRAFT] agent-authored 2026-09-09, c388d0cc, vetoable
>
> Read the prefix as an authoring convention, not only as a precision
> knob: write `../foo.md` to ask that it resolve, `foo.md` to mention
> it. A backticked path can be a link, or a string quoted from
> elsewhere -- a path another file's `why:` holds, a name a rename
> retired and an ADR keeps as provenance. Only a link must resolve
> here, and a quotation written as one is a defect in the prose, not
> in the tool. Two of the three broken links in `docs/dev` on
> 2026-09-09 were exactly that (commit `767d56a`), and a third of the
> species -- a command example with a trailing placeholder -- is
> already a regression case in
> `../../../.claude/todo.kb/2026-07-25-000-Test-coverage-for-llm-kb-validate-links.md`.

Checks three sources: frontmatter path fields, backticked body paths,
and markdown link destinations (inline `[t](../x.md)` and reference
definitions `[label]: ../x.md`, wrapped or not). URLs and bare `#anchor`
destinations are skipped; a trailing `#anchor` is stripped before
resolving. Destinations pass the same `--strict`/`--lax` shape gate as
backticked paths. Folding it
into `llm.kb-validate` proper is tracked in
`../../../.claude/todo.kb/2026-06-03-000-validate-path-references.md`.

# When a claims-kb tool is not installed

A `llm-claims-kb-*` console script is missing from `$PATH`, or `llm_claims_kb` does not import.

`uv add llm-claims-kb` from within this workspace also puts
`llm-claims-kb-ownership`/`-dot`/`-flatten`/`-mentions`/`-grounding` on `$PATH`
as installed console scripts (see Tools provided below) -- and code
that imports `llm_claims_kb` directly gets the package too.
`llm-claims-kb` is a workspace member, so `uv add` detects the
sibling and wires `tool.uv.sources` to it -- no PyPI lookup, no
manual `[tool.uv.sources]` edit.

From a separate repo (not a workspace member), add it explicitly as
an editable path dependency:

```sh
uv add --editable ../relative/path/to/bukzor-agent-skills/llm-claims-kb
```

Editable matters: without it, `uv sync` snapshot-builds llm-claims-kb
once and later edits to its source don't reach the consumer until
the next sync. `[tool.uv.sources] llm-claims-kb = { path = "...",
editable = true }` is the resulting/equivalent manual form.

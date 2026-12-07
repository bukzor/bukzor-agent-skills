# Before adding llm-kb as a Python dependency

Read when `uv add llm-kb` (or an equivalent dependency edit) is about to run, to get `llm.kb-validate` on `$PATH` or to import `llmd`.

`uv add llm-kb` from within this workspace also puts `llm.kb-validate`
on `$PATH` as an installed console script (see Tools Provided below)
-- and code that imports `llmd` directly gets the package too.
`llm-kb` is a workspace member, so `uv add` detects the sibling and
wires `tool.uv.sources` to it -- no PyPI lookup, no manual
`[tool.uv.sources]` edit.

From a separate repo (not a workspace member), add it explicitly as
an editable path dependency:

```sh
uv add --editable ../relative/path/to/bukzor-agent-skills/llm-kb
```

Editable is enforced: without it, `uv sync` snapshot-builds llm-kb once
and later edits to its source never reach the consumer, so
`llm.kb-validate` refuses to run from such a copy. `[tool.uv.sources] llm-kb = { path = "...", editable =
true }` is the resulting/equivalent manual form.

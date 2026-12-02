---
managed-by: Skill(llm-subtask)
status: not-started
---

# Language server on the frontmatter validator

Put `llmd.frontmatter_validate` in the editor as a language server, so the
one implementation that understands `skill://`, the llmd dialect, and
markdown frontmatter is also the one that reports problems while editing.

## Problem Statement

The validator is the authority on whether a `.kb/` file is well-formed, but
it speaks only through a command line. The editor's stand-in,
yaml-language-server, is a generic JSON Schema checker: it flags the
dialect's `date` and `instant` types as errors, cannot take `skill://` as a
document's schema, and never sees markdown frontmatter, which is where the
governed data lives. Findings: `2026-11-22-000-*` in the sub-kb.

## Current Situation

Diagnostics reach the editor through a lint-on-save hook that runs the
command line (see `~/.vim/lua/bukzor/lsp.lua`), or not at all. That hook
covers the "report errors" feature. A language server is worth building
only for what a one-shot command cannot give: completion, hover, and
navigation.

## Proposed Solution

A pygls server in this package whose handlers call the validator's existing
functions. Staged so each stage is useful alone:

1. Diagnostics on open/change/save, from buffer text. Parity with the lint
   hook; proves the wiring.
2. Hover: the governing schema's `description` for the key under the cursor.
3. Completion: property names and enum values from the governing schema.
4. Definition: `$ref` targets (including `skill://` and fragments) and
   path-valued frontmatter fields.

## Implementation Steps

- [ ] Prerequisite, shared with the lint hook: validation errors carry the
      instance path and a source position, not only a formatted string
- [ ] Prerequisite, shared with the lint hook: validate text handed in,
      not only a file read from disk
- [ ] Stage 1: pygls server, diagnostics only, with a test that drives it
      over stdio
- [ ] Editor wiring: a `vim.lsp.config` entry in `~/.vim`
- [ ] Stage 2: hover
- [ ] Stage 3: completion
- [ ] Stage 4: definition; retire the fragment search in
      `~/.vim/pack/invented-here/start/skill-uri/`

## Open Questions

- Does the server also validate `*.jsonschema.yaml` files against their
  declared dialect, or only the data they govern?
- Is link checking (`bin/llm.kb-validate-links`) folded in as a second
  diagnostic source?
- Where does the pygls dependency live: this package, or an optional extra?

## Success Criteria

- [ ] A frontmatter error shows at the offending line in nvim, in an
      unsaved buffer, with no yaml-language-server involved
- [ ] A schema using `type: date` raises no diagnostic
- [ ] Completion offers a schema's enum values inside markdown frontmatter

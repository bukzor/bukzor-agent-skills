# Options surveyed for editor diagnostics (2026-11-22)

- Lint hook running the command line on save. Smallest; diagnostics only.
  Chosen as the first step, and its two prerequisites are the server's.
- Language server on the validator. This todo. Earns its cost at hover,
  completion, and definition; for diagnostics alone it matches the hook.
- Generic wrapper servers (efm-langserver, none-ls). A lint hook by
  another route; nothing gained where nvim-lint is already wired.
- Proxy in front of yaml-language-server, answering its schema requests
  and dropping its dialect false positives. Keeps its completion in schema
  files; still blind to frontmatter, and filters by message text.
- Bundle step: compile dialect schemas into stock 2020-12 with `skill://`
  references inlined, for any commodity tool to consume. Loses the
  extension types' meaning and adds a generated artifact to keep fresh.
- Embedded-language bridge (treesitter injection plus otter.nvim) to run
  yaml-language-server on frontmatter. Depends on the bundle step too.
- Quickfix list from the command line (`:make`). Whole-collection view
  rather than per-buffer; complements the hook once output is
  machine-readable.

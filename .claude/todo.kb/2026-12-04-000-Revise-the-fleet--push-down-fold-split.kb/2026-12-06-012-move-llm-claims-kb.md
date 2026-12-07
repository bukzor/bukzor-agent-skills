---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - CLAUDE.md
  - 2026-12-06-002-measure-llm-claims-kb.md
  - ../../../llm-claims-kb/SKILL.md
---

# `llm-claims-kb`: move what a minority of its loads use

**Parent:** <https:../2026-12-04-000-Revise-the-fleet--push-down-fold-split.md> (wave 2)

## Problem Statement

Do the move unit in `CLAUDE.md` for `llm-claims-kb`:

- "llm-claims-kb-grounding" (364 words, 6 of 34 loads since it existed) -> `when/choosing-which-claims-to-rule-on-next.md`. One line stays: its name, what it answers, the invocation.
- "llm-claims-kb-ownership": the `--idle` and `--candidates` paragraphs only (7% and 4%). `--trespass` and the default scan stay (26%).
- The `setup:` block (118 words, 1 load) -> `when/a-claims-kb-tool-is-not-installed.md`. The `triggers:` entry in that fenced block stays where it is.
- "Layout": the paragraph on a claim taking a directory of its own, `<slug>/LABEL.md` (152 words, 0 loads) -> `before/giving-a-claim-its-own-directory.md`.
- "What this is not" (218 words, at most 12%) -> `when/a-claims-directory-may-be-a-discourse-graph.md`. One line stays, saying a bare `claims.kb/` beside `questions.kb/` is `Skill(llm-discourse-graph)`.

Not in this unit: flatten's and mentions' paragraphs, the mapping table, and the 2026-12-04 `[!@bukzor]` callout in Layout.

**Scope (only these files):** this file; `llm-claims-kb/`.

## Steps

## Decisions

## Open Questions

## Final report

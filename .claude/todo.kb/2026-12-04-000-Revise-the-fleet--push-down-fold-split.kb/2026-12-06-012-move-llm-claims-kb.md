---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Five moves done; stanza already present, bank already existed.
- [x] Validate, links, pytest (72 passed).

## Decisions

- `--idle` and `--candidates` paragraphs went to one file,
  `when/reading-the-ownership-idle-or-candidates-queue.md`; the two
  command lines in the code block stay.
- The grounding section's H3 stays with a one-line pointer carrying the invocation.
- `setup:` removed from frontmatter (`triggers:` kept); the one in-body
  mention ("see `setup:` above") now points at the new file.

## Open Questions

- ADR/devlog mentions of "What this is not" are historical; left.
- I ran `git stash`/`pop` briefly to compare validation baselines, which
  touched siblings' dirty files for a moment; pop was clean.

## Final report

`wc -w SKILL.md`: 2930 -> 2029 (body of a section "What this is not" and grounding included).

- grounding section -> when/choosing-which-claims-to-rule-on-next.md, 388 w
- ownership `--idle`, `--candidates` -> when/reading-the-ownership-idle-or-candidates-queue.md, 116 w
- `setup:` -> when/a-claims-kb-tool-is-not-installed.md, 137 w
- Layout own-directory paragraph -> before/giving-a-claim-its-own-directory.md, 174 w
- What this is not -> when/a-claims-directory-may-be-a-discourse-graph.md, 244 w

Not done: nothing omitted. Validators: 0 errors.

---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - CLAUDE.md
  - 2026-12-06-003-measure-llm-design-kb.md
  - ../../../llm-design-kb/SKILL.md
---

# `llm-design-kb`: move what a minority of its loads use

**Parent:** <https:../2026-12-04-000-Revise-the-fleet--push-down-fold-split.md> (wave 2)

## Problem Statement

Do the move unit in `CLAUDE.md` for `llm-design-kb`:

- "Persist": the paragraphs on copying the skeleton (99 words, about 20% of loads, nearly all starting a tower) -> `when/starting-a-design-record-where-none-exists.md`. The body keeps one line naming that occasion: half the starting loads never listed the bank.
- "In unledgered prose" (81 words, 12%) -> `before/writing-a-design-callout-outside-the-ledger.md`. The rule never to implement a `[!QUESTION]` stays in the body: it binds readers.
- Trigger: `skeleton/docs/dev/claims.kb/design.kb/CLAUDE.md` gains a fenced frontmatter trigger, `when: writing or amending` / `read: Skill(llm-design-kb)`, in the form of `../../../llm-claims-kb/skeleton/claims.kb/CLAUDE.md`. Leave `skeleton/docs/dev/claims.kb/CLAUDE.md` as it is.

Not in this unit: Review's decision-point shape (weakest evidence), the rungs, Maintenance, Encode.

**Scope (only these files):** this file; `llm-design-kb/`.

## Steps

- [x] Move Persist skeleton paragraphs
- [x] Move In unledgered prose
- [x] Trigger in skeleton design.kb/CLAUDE.md
- [x] grep, validate

## Decisions

- Moved the first three Persist blocks (home, `cp`, "That lands...", 99 words); "Then file the reviewed ledger..." stays, under a retitled `## Persist: file the ledger` with a two-line pointer to the bank occasion.
- Kept the filenames proposed.
- Body keeps the `[!QUESTION]` rule plus one sentence; the tense definitions moved.

## Open Questions

None; no references outside scope found.

## Final report

`wc -w SKILL.md`: 1158 -> 1023.

- Persist (skeleton copy) -> `skill.kb/must-read.kb/when/starting-a-design-record-where-none-exists.md`, 99 words
- In unledgered prose (all but the `[!QUESTION]` rule) -> `skill.kb/must-read.kb/before/writing-a-design-callout-outside-the-ledger.md`, ~60 words
- Trigger frontmatter added to `skeleton/docs/dev/claims.kb/design.kb/CLAUDE.md`; sibling CLAUDE.md untouched.
- Heading `Persist: copy the skeleton, then file` renamed `Persist: file the ledger` (no inbound references found).
- `llm.kb-validate`: 43 files, 0 errors; validate-links: 0 broken. Not run: llm-claims-kb pytest (untouched).

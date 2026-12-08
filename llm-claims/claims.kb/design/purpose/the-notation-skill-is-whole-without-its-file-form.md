---
label: SKILL_BOUNDARY
standing: user
authority: "@bukzor 2026-12-03, session 29047d18"
---

# The Notation Skill Is Whole Without Its File Form

> [!@bukzor] 2026-12-03, 29047d18
> There must be no dependency from llm-claims to llm-claims-kb, and it's
> a very valid activity to improve a claim-ledger sans kb. my intent is
> that llm-claims is everything agents need in order to work in the
> notation, apart from its on-disk serialization, and llm-claims-kb is
> everything needed in addition when serialized to disk

> [!DRAFT] 2026-12-03, 29047d18, derived from the quote above; vetoable

`llm-claims` holds everything an agent needs to work in the notation:
to read a ledger, write one, govern it and improve it, in a chat or in a
single file. `llm-claims-kb` holds what serializing a ledger to a
directory adds, and nothing else. Dependency runs one way: `llm-claims-kb`
cites `llm-claims`, and an agent holding only `llm-claims` lacks nothing
it needs.

One consequence, the agent's reading:

- A quality pass that judges the notation, the occasions it is due at and
  the sweep that runs it are `llm-claims`' own. `llm-claims-kb` adds the
  scans and the passes that only a directory of files needs, and its
  sweep runs `llm-claims`' first.

> [!@bukzor] 2026-12-03, 29047d18, sensatim: a signpost is not a
> dependency.

A line in `llm-claims` that sends a reader to `llm-claims-kb` at the
moment they serialize is a signpost, and it may stay. It is a dependency
only if the reader needs what is behind it while still working in the
notation.

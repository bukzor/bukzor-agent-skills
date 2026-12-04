---
managed-by: Skill(llm-subtask)
status: not-started
---

# Fold review-open-questions into llm-claims

**Priority:** Medium
**Complexity:** Medium -- one skill's 164 lines, sorted into four homes
**Context:** 2026-12-04, session 29047d18 (`llm-claims-structure`), on reading
the held-open-question clauses a sub-agent had added to
`review-open-questions/SKILL.md`. A strawman from the owner; not ruled.

## The proposal

> [!@bukzor] 2026-12-04, 29047d18
> I feel like this skill is hampered by lack of structure provided by llm-claims.
> Perhaps: (a strawman proposal)
>
> - have review-open-questions recommend a refactoring of "open questions" to /llm-claims form
> - then move the process to llm-claims process documentation
> - and "review open questions" (sensatim) becomes an "occasion" (via skill.kb/must-read.kb) for some procedures
> - the always-salient bits move to llm-claims/SKILL.kb, directly

## What bears on it

> [!DRAFT] agent-authored 2026-12-04, vetoable

- The fleet ledger already says the two skills are one thing. `COURTS`
  (`../../../docs/dev/claims.kb/strata.claims.kb/fleet.kb/the-courts-are-the-sigils.md`):
  "one verdict taxonomy at two enforcement grades", kept aligned by that
  claim because neither skill may cite the other. Folding one into the other
  retires the claim's job. `one-skill-beats-two-that-overlap.md` in
  `docs/dev/claims.kb/design.claims.kb/authorship.kb/` is the rule for it.
- `review-open-questions` coins its own vocabulary for what the notation
  marks: a court, a species named by what silence does, a kill. Each clause
  added for `?+` and `?!` had to restate the notation in that vocabulary.
- `llm-claims` already has the occasion:
  `skill.kb/must-read.kb/before/presenting-claims-to-the-user.md`. Two homes
  for one occasion.
- The description is the only text that loads from cold. An occasion in
  `llm-claims` fires only once `llm-claims` is loaded, so the trigger words
  in `review-open-questions`' description need a home that is always read:
  `llm-claims`' description, or a shell skill that keeps the slash command
  and holds nothing else.

## Where each part would go

- [ ] The law (cheapest competent court; a wrong-court settlement is void
      both ways): already claims, `VENUE` and `settle-at-the-cheapest-judge.md`.
      The manual needs at most a sentence
- [ ] The sweep (exhaust the cheap courts, the kill list, cluster grain, the
      tally): `llm-claims/skill.kb/procedures.kb/`, reached from
      `before/presenting-claims-to-the-user.md`
- [ ] The reply (pointers, questions, rationales, principles, rulings): a
      new occasion in `llm-claims`, after the user answers a batch
- [ ] Registers (presenting in place, ruling by edit, the standing scan):
      `llm-claims-kb`, since it is about a ledger in files
- [ ] First step of the sweep: put the unruled items in ledger form, one
      line each, so that every item has a label and a mark before it is sorted
- [ ] Decide the trigger's home, per the last point above. The owner's
      suggestion, 2026-12-04: a `must-read.kb/` entry ("i feel like
      /llm-must-read-kb fits that use case well?"). The agent agrees: a bank
      the host `CLAUDE.md` wires is listed on the first tool call, its
      filename costs a tenth of a description, and the owner's bank already
      holds the neighbouring juncture,
      `~/.claude/must-read.kb/before/asking-several-questions-or-a-multipart-review.md`.
      The entry's body would say: load `Skill(llm-claims)` and run its
      sweep. Two costs: the bank is the operator's, so the fleet cannot ship
      the entry and each host adopts it; and the `/review-open-questions`
      command goes unless a command file keeps it
- [ ] Retire or re-charter `COURTS`

## Depends on

The sweep sorts each item by its court, and a pending claim's court is
recorded only in prose
(`../../claims.kb/design.claims.kb/structure.kb/where-is-the-court-of-a-pending-claim-recorded.md`).
The fold can go ahead with the court in prose; it is the first real consumer
of an answer.

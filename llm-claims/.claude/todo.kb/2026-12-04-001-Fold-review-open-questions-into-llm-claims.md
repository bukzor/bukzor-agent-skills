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
- A skill's description is the text that loads from cold and ships with
  the skill, so the occasion to load `llm-claims` for a review goes there
  (the owner's ruling, below).
- Weight, measured 2026-12-04 at the owner's question whether `llm-claims`
  is getting overweight. Its description is 54 words and its `SKILL.md`
  1780, of which the Core block is 205; `review-open-questions` is 66 and
  1483. Folded, the review's body lands in files that load on an occasion,
  so the always-loaded cost is the description clauses alone. The fleet's
  `DOMAINS` and `PARSIMONY` (`docs/dev/claims.kb/design.claims.kb/authorship.kb/`)
  put a separable part at the grain of the occasion-gated file, and move a
  skill boundary only for a new domain. The weight that is not gated is
  `SKILL.md` outside its Core block.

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
- [ ] The trigger's home is `llm-claims`' description.

      > [!@bukzor] 2026-12-04, 29047d18
      > if the occasion *to load a skill* is somethign that should "ship with"
      > a bukzor-agent-skills skill, it belongs in the skill description

      So the clauses of `review-open-questions`' description that still
      apply move into `llm-claims`' description, and the occasion that
      reaches the sweep once the skill is loaded is an entry in its
      `skill.kb/must-read.kb/`. No shell skill, and no entry in an
      operator's own bank. The `/review-open-questions` command goes with
      the skill
- [ ] Retire or re-charter `COURTS`

## Depends on

The sweep sorts each item by its court, and a pending claim's court is
recorded only in prose
(`../../claims.kb/design.claims.kb/structure.kb/where-is-the-court-of-a-pending-claim-recorded.md`).
The fold can go ahead with the court in prose; it is the first real consumer
of an answer.

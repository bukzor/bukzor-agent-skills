---
managed-by: Skill(llm-subtask)
status: not-started
---

# Apply SHARED_NEED and OCCASION_SPLIT across the fleet

**Priority:** Medium
**Complexity:** Medium per skill; the measurement comes first
**Context:** 2026-12-04, session 29047d18 (`llm-claims-structure`). The owner
ratified `SHARED_NEED` and ruled `OCCASION_SPLIT` that day
(`../../docs/dev/claims.kb/design.claims.kb/authorship.kb/`), then asked for
them to be applied to the field of skills. A first pass, from section sizes
and descriptions. Nothing here is measured from real loads.

> [!DRAFT] agent-authored 2026-12-04, vetoable: everything below

## What the rules predict, before looking

A skill with one loading occasion cannot be overweight under `SHARED_NEED`:
whatever its body holds, its one occasion needs. Weight is a property of
skills with several occasions, and it shows as body text that only some of
them use. So the screen is: several occasions, a large body, few
occasion-gated files.

## llm-claims, with review-open-questions notionally folded in

Seven loading occasions, in three groups:

| Group | Occasions | Needs |
|---|---|---|
| keep a ledger in a chat | a `claim` command; claims churn | Core, the marks, arrows, Commands |
| work on a ledger that exists | reading, editing or improving one | Core, the marks, arrows, statuses; Theories and Commentary if the ledger uses them; the passes |
| get rulings | presenting a batch; walking open questions; work about to calcify; a reply of rulings | Core, the marks, the sweep, the reply rules |

Shared by all seven: the Core block, what each mark means, and arrows:
about 670 of 1721 words. By `SHARED_NEED` the body shrinks to that, and
Statuses (200), Theories (430), Commentary (102) and Commands (177) each go
behind the occasion that needs them. The review's 1412 words arrive already
gated.

`OCCASION_SPLIT` does not fire. The third group shares about a third of its
need with the others and the first shares four fifths, so no group's shared
need is minimal, and what they share is the whole of the slimmed body.

## Elsewhere in the fleet

Overweight by the screen, most to least:

- [ ] `llm-claims-kb`, 2790 words, 4 gated files. "Tools provided" is 1332
      words describing five commands, each used at its own occasion
- [ ] `llm-must-read-kb`, 1726 words, 15 sections, no gated files: the skill
      that defines occasion-gating does not use it
- [ ] `llm-kb`, 2192 words. "Frontmatter Directives" (525) and "Tools
      Provided" (452) are needed by some of its four occasions only
- [ ] `llm-subtask`, 1199 words, 12 sections, no gated files. One measured
      load, this session: `subtask list` used the command list and the
      example, about 280 words
- [ ] `claude-code-archeology`, 1517 words, no gated files. "Rewinding" (352)
      and "Recovery after a crash" (279) each serve one of its occasions

Not overweight, though large: `subagent-handoffs` (1358) and `formalize`
(963) have one occasion each, and a load uses the body whole.

Where `OCCASION_SPLIT` fires:

- [ ] `llm-collab`. Its occasions are coordinating with live sessions and
      writing an ADR or devlog entry. The second needs nothing the first
      does. The body is already 355 words with a bank, so the gain is in
      routing, not load; `docs/dev/adr/2026-09-19-000-llm-collab-owns-peer-session-coordination.md`
      bears on it

Where the same rules point at a merge, the other face of `EFFICIENCY`:

- [ ] `llm-claims` and `llm-claims-kb`: maintaining a ledger directory needs
      everything reading a ledger does. The owner ruled on their boundary
      (`SKILL_BOUNDARY`), not on whether there are two
- [ ] `llm-sessions` into `llm-subtask`: already an idea,
      `../../llm-subtask/.claude/ideas.kb/2026-05-22-000-fold-llm-sessions-into-llm-subtask.md`

## First step

- [ ] Measure before cutting. For each load of a skill in past sessions,
      which occasion fired and which sections the session went on to use
      (`Skill(claude-code-archeology)`). The figures above are estimates
      from section sizes, and one load of `llm-subtask`

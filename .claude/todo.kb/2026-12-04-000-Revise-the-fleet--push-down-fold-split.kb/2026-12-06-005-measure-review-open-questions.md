---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - CLAUDE.md
  - ../2026-12-04-000-Revise-the-fleet--push-down-fold-split.md
  - ../../../review-open-questions/SKILL.md
---

# `review-open-questions`: measure its loads

**Parent:** <https:../2026-12-04-000-Revise-the-fleet--push-down-fold-split.md> (wave 1)

## Problem Statement

Do the measurement unit in `CLAUDE.md` for `review-open-questions`.

Known going in, from `trash/pilot/fleet.py`, unverified: 35 sessions and 9 sub-agents, 1483 words. The owner has an unruled proposal to fold it into `llm-claims`: `llm-claims/.claude/todo.kb/2026-12-04-001-Fold-review-open-questions-into-llm-claims.md`. Report how many of its loads had `llm-claims` or `llm-claims-kb` loaded too, and do not argue the fold.

**Scope (only these files):** this file; `trash/pilot/review-open-questions/`.

## Steps

- [x] 1. Find every load (Skill tool call, `<command-name>`), sessions and sub-agents
- [x] 2. Class each load's occasion from the prompt before it; co-loads of `llm-claims`/`-kb`
- [x] 3. Define this skill's work in a transcript; count sessions doing it unloaded
- [x] 4. Per `##` section: words, marker, loads that used it
- [x] 5. Final report; commit this file

Scripts and outputs: `trash/pilot/review-open-questions/{loads,occ,use,noload,control}.py`,
each beside its `.txt`.

## Decisions

- **Loads parsed per record, not by regex over the raw file.** `fleet.py`'s
  35 sessions + 9 sub-agents is wrong for this skill: 7 sub-agents and 1
  session only *contain* the string `<command-name>/review-open-questions`
  inside tool output (archeology agents reading transcripts), and 2 real
  `Skill` calls were missed because their JSON was serialized with spaces.
- **Forked copies deduped** on the load record's timestamp: 38 files, 36
  distinct loads (34 sessions, 2 sub-agents).
- **All 36 loads classed** (under the 40 threshold).
- **"Unloaded need" judged by hand**: a regex pass flagged 28 sessions; I
  read each flagged prompt/message and kept 15. Two flagged files were
  branch copies of a session that did load it; dropped.
- **Markers calibrated against a control**: the same markers run on those 15
  unloaded sessions, from the flagged turn for 4 user prompts. A marker
  firing about as often in the control as in the loads says nothing.

## Open Questions

- The detector for unloaded need found only 17 of the 34 loading sessions,
  so it misses about half; the true unloaded count is likely ~2x 15. Not
  pursued: it needs a reader, not a regex.

## Final report

**1. Who loaded it.** 36 loads, 2026-08-09 (creation) to 2026-12-02; none since
the 12-03 edits. Sessions by month, Aug-Dec: 16, 15, 0, 2, 1; sub-agents: 2, all
in August. 29 by `Skill` call, 7 by the user typing `/review-open-questions`. Occasions, classed
by me from the prompt (and the agent's words) before each load; rough, one label each:

| occasion | loads |
|---|---|
| user asked in words to present/explain the opens ("help me understand the opens, in detail") | 5 |
| user typed the command | 7 |
| a reply of rulings to adjudicate | 7 |
| end-of-work sweep (`/session-end`'s pointer; one sub-agent's report) | 6 |
| `/align` step 2 sent it (`align/SKILL.md:37`) | 5 |
| agent's own batch before presenting (2 after sub-agent hand-backs) | 4 |
| a sub-agent's brief ordered it | 1 |
| the skill's own upkeep | 1 |

Co-loads (asked for the fold): of 36 loads, `llm-claims-kb` only in 13, both in 5,
`llm-claims` only in 1, neither in 17 (any time in the session). Before the load:
10 had either, 26 neither.

**2. Who needed it and did not.** The work, defined without the skill's words:
the user asks for open items/judgment calls to be presented or walked through;
the agent puts 3+ questions to the user asking for a ruling; the user rules on
an agent's batch. Of 444 top-level sessions since 08-09 that did not load it,
15 did this work on my reading of each hit: 8 user asks, 4 agent batches, 3
ruling replies; by month 5, 5, 1, 2, 2 (Aug-Dec); 10 of the 15 had `llm-claims(-kb)`
loaded. The same prompt, "Help me understand the opens, in detail. must-read:
several questions", loaded it in two sessions on 09-22 and not in a third. Since
October: 3 loads, 5 unloaded needs. Weakness: the detector recalls about half the
known loads, so the unloaded figure is a floor, likely about 30.

**3. What each load used.** Body 1412 words (+70 frontmatter). Marker window:
load to 4th user prompt after; control: same markers on the 15 unloaded sessions.

| section (words) | marker | loads /36 | control /15 |
|---|---|---|---|
| intro: unruled + species (115) | "standing recommendation", "silence lets/leaves", "unruled" | 16 | 2 |
| ...held-open clauses (~45 here + 122 below, DRAFT 12-03) | `held open`, `LABEL?+`/`?!` | 0 | 1 |
| One law (600): courts list | "court", "by the record/check/witness", "cheaper" | 27 | 4 |
| ...own license | "own license", "did it" | 6 | - |
| ...kill paragraph (127) | "kill(s/ed/ list)" | 11 | 4 |
| The owner's court (233): tally | "swept", "tally" | 28 | 2 |
| ...audit lists | "not decisions", "leftovers", "audit trail" | 16 | 0 |
| The reply (215) | loaded at a reply (occasion above) | 7 | - |
| ...after-reply words | "amended plan", "stays open", "filed" | 19 | 7 (marker is noise) |
| Registers (245): rulings filed | writes with `standing:`/`[!@bukzor]`/`[!DRAFT]` | 6 | 5 (no signal) |
| ...in place | "in place", "by editing" | 22 | not run (generic) |
| ...the standing scan | `grep ... standing\|holder` run | 0 | - |

All markers see writing only: floors. The skill has no `skill.kb/`,
`reference.kb/` or `templates/`.

**4. Occasions.** Fired: *before presenting a batch* (4 own batches; 6 sweeps and
5 `/align` asks, though pointers in those texts routed them, not the description);
*asked to walk through* (12); *a reply of rulings* (7). Never fired cleanly:
*delegated work about to calcify*; the nearest are 2 hand-backs. Omitted: the
end-of-session sweep and `/align`'s ask.

**5. Push-down candidates.**
- The held-open clauses, ~167 words: 0 of 36 loads, because none came after they
  were written. Recognized by form (`?+`, `?!`), so the occasion needs no text.
  Bank file: `review-open-questions/skill.kb/must-read.kb/before/sweeping-a-held-open-question.md`.
  Weakness: zero exposure, not zero use.
- Registers, "In place means..." and the standing scan, ~121 words: the scan
  ran 0 times; ledger filing is indistinguishable from the control. The occasion
  is "the register is a claim ledger in files", recognizable from the path.
  Bank file: `.../before/filing-rulings-into-a-claim-ledger.md`. Weakness: placement
  is read, not written, so the marker can't see use.
- Kill paragraph, 127 words: 11/36 vs 4/15 control, weak; its occasion arises
  inside the sweep. Listed, not proposed.

Must stay: the intro's unruled (the occasion is recognized by it), the courts
(27/36), the owner's court (28/36), the reply (7 loads came for it; 30 of 36
loads saw a user prompt follow). Groups: presenting (29) and reply (7) loads
share the law; courts fired in 3 of the 7 reply loads, tally in 4.

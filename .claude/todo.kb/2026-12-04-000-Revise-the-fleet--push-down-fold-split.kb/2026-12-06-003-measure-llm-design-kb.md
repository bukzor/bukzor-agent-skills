---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - CLAUDE.md
  - ../2026-12-04-000-Revise-the-fleet--push-down-fold-split.md
  - ../../../llm-design-kb/SKILL.md
---

# `llm-design-kb`: measure its loads

**Parent:** <https:../2026-12-04-000-Revise-the-fleet--push-down-fold-split.md> (wave 1)

## Problem Statement

Do the measurement unit in `CLAUDE.md` for `llm-design-kb`.

Known going in, from `trash/pilot/fleet.py`, unverified: 70 sessions, 1158 words. It ships a skeleton that is copied once per project: separate the loads that started a tower from the loads that extended one.

**Scope (only these files):** this file; `trash/pilot/llm-design-kb/`.

## Steps

- [x] Find every load (session, sub-agent, slash) and its month
- [x] Class each load's occasion; separate tower-starting from tower-extending loads
- [x] Count sessions that did design-record work unloaded
- [x] Per `##` section: words, and loads that used it; reads of `skill.kb/` files
- [x] Occasions vs description; push-down candidates; final report

## Decisions

- **Two eras.** Today's six sections landed 2026-08-29 (the ledger
  rewrite); before it the body was `Layers / Alternatives Considered /
  Doc-Driven Development / Maintenance`, numbered towers. Section use is
  measured on the 24 ledger-era loads only; the 52 earlier loads read a
  different body.
- **Dropped false loads.** `api-request-blob` records replay a session's
  context without a timestamp; counting them added 5 phantom loads. Forked
  transcripts sharing a load timestamp count once. Hence 75 files / 76
  loads, not fleet.py's 70 + sub-agents.
- **Start vs extend by git.** A load "started" a tower when the tower's
  `design.md` was first committed after the load (checked per repo).
- **Need marker is Write/Edit only.** A Bash marker matched any command
  that mentioned a tower path (commits, `cat`), so it was discarded.

## Open Questions

- Are the 19 unloaded ledger-era sessions worse for it? Unchecked, as in
  the pilot. Most are small edits to one deliverables file mid-implementation.

## Final report

Scripts and outputs: `trash/pilot/llm-design-kb/` (`scan.py` first; `*.out`).

**1. Who loaded it.** 75 transcripts (67 sessions, 8 sub-agents), 76 loads, 3 by slash.

| month | 07 | 08 | 09 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|
| sessions / sub-agents | 24 / 2 | 24 / 4 | 5 / 0 | 9 / 0 | 4 / 2 | 1 / 0 |
| loads | 27 | 28 | 5 | 9 | 6 | 1 |

Newest 40 (08-10 to 12-02), classed by me, roughly, from the prompt before
each load and what it then wrote: revise an existing tower at the user's
word 14; session wrap-up (`/session-end`, `/persist-clarity`) 7; start a
tower 6; sub-agent briefed into towers 6; implement from the tower 4
("I want to start on this bit: @…/components.kb/create.md"); review or
skill upkeep 3. Of the 24 ledger-era loads, git dates say 6 started a
tower (one a second ledger beside a first) and 18 worked on an existing one.

**2. Needed, not loaded.** Marker: a Write/Edit inside a ledger tower
(`claims.kb/design.md`, `claims.kb/design.kb/`) or numbered one
(`*design*.kb/0N0-…`), outside the skill's tree; forks merged.

| era | loaded before first write | loaded after | never |
|---|---|---|---|
| pre (to 08-29) | 29 | 8 | 14 |
| ledger (08-30 on) | 16 | 3 | 19 |

Weak: one edit counts; reading a tower to implement from it is unseen.
14 of the 19 are `my-own-shadertoy`/`bukzor.sandbox`, mostly <8 edits
mid-implementation (often `deliverables.kb/milestone-ladder`), though
that repo's `CLAUDE.md` names the skill; 7 loaded `llm-claims-kb`
instead. One started a whole tower unloaded (`prototype.llm-postbox`,
08-31, 56 writes); the next day's session there loaded it.

**3. Use.** Ledger era only (today's sections landed 08-29), 24 loads,
6 start / 18 other. Markers see writing, not reading: floors.

| section | words | used | start | other | marker |
|---|---|---|---|---|---|
| preamble+IMPERATIVE | 96 | 19 | 4 | 15 | bank `ls` or any `skill.kb/` read |
| The rungs | 315 | 18 | 6 | 12 | wrote a ledger rung path, or `--trespass` (12) |
| Encode | 169 | 10 | 5 | 5 | `(todo)`/`todo: true` written; chat ledger ≥3 lines: 3 |
| Review | 141 | 6 | 3 | 3 | `verdict:` or struck label written |
| Persist | 132 | 9 | 4 | 5 | skeleton `cp` (5: 4 start, 1 re-copy) or tower Write with `standing:` |
| Maintenance | 145 | 21 | 6 | 15 | Edit of a tower file, or the sweep read |
| In unledgered prose | 81 | 3 | 1 | 2 | `[!TODO]`/`[!QUESTION]` written outside a tower |

`skill.kb/` reads, loads per file, all eras: `when/deciding-what-a-design-claim-should-say`
13; bank listing 12; `when/meeting-a-numbered-design-kb-tower` 5;
`principles.kb/state-properties-not-mechanisms` (now `quality-passes.kb/`) 4;
`when/a-design-claim-overlaps-…` 3; `procedures.kb/run-quality-passes` 3;
`after/editing-…`, `before/committing-…` 2 each; skeleton files 1-3.
The IMPERATIVE `ls` ran in 15 of 18 extending loads, 3 of 6 starting.

**4. Occasions**, the description's clauses against the newest 40:
*starting or extending* fired 20 (6/14). *What a system is for or must
do*: not separable from it; 1 fits alone. *Which rung a statement belongs
on*: never a prompt; arises inside the work, where the bank's most-read
entry serves it (over-defined). *A decision with the options it beat*: 1.
*Meeting a numbered tower*: never a prompt, but 41 loads wrote one.
Omitted, observed: session wrap-up 7, routed by `/session-end`'s "If
`Skill(llm-design-kb)`: run the maintenance checklist"; a sub-agent whose
brief names a tower 6; implementing from a tower 4.

**5. Push-down candidates.** Start and the rest share the rungs and
Maintenance in full: no split signal.

- **Persist, bootstrap** (the `cp` paragraphs, 99 words): 4-5 of 24
  (17-21%), all but one starting a tower. Occasion: no
  `claims.kb/design.md` yet. Bank: `when/starting-a-design-record-where-none-exists.md`.
  Half the starting loads skipped the bank `ls`; the body must still name this occasion.
- **In unledgered prose** (81): 3 of 24 (12%). Occasion: writing a callout
  or README outside the ledger. Bank: `before/writing-a-design-callout-outside-the-ledger.md`.
  Its "never implement a `[!QUESTION]`" binds readers too, unmeasured.
- **Review, decision-point shape** (~35 of 61 words), inside 6 of 24.
  Bank: `when/a-design-question-gets-a-second-answer.md`. Weakest.
- **Stays:** the rungs (18/24), Maintenance (21/24, plus `/session-end`),
  Encode's tense rule (10/24, both groups). Encode's chat-draft paragraph
  (59) was followed in 3 of 24: a compliance gap, not a push-down.

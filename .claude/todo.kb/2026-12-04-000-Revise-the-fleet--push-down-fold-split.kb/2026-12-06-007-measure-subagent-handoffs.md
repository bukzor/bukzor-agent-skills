---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - CLAUDE.md
  - ../2026-12-04-000-Revise-the-fleet--push-down-fold-split.md
  - ../../../subagent-handoffs/SKILL.md
---

# `subagent-handoffs`: measure its loads

**Parent:** <https:../2026-12-04-000-Revise-the-fleet--push-down-fold-split.md> (wave 1)

## Problem Statement

Do the measurement unit in `CLAUDE.md` for `subagent-handoffs`.

Known going in, from `trash/pilot/fleet.py`, unverified: 14 sessions, 1412 words, all since November. It has one loading occasion, so look for sub-occasions inside a load: decomposing, briefing, receiving, amending, resuming, closing. Count how far each load got through its Procedure.

**Scope (only these files):** this file; `trash/pilot/subagent-handoffs/`.

## Steps

- [x] Find every load (tool call or slash), sessions and sub-agents
- [x] Class each load's occasion from the prompt before it
- [x] Per load, markers for each Procedure step and `##` section; reads of `templates/` and `claims.kb/`
- [x] Count sessions that did the method's work without loading it
- [x] Final report

## Decisions

- `04ffe457` is dropped from every count: it shares 1159 records with
  `4de1e1c6` (same first timestamp, same prompt), so it is a fork, not a
  second load. That leaves 14, matching `fleet.py`.
- A load "uses" what happens anywhere after it in the same transcript, as in
  the pilot. Sessions run for days, so a late marker may owe nothing to the
  load.
- Briefs are often written by Bash heredoc, not `Write`; the brief marker
  takes both.

## Open Questions

- Is a read-only reviewer launched with an inline prompt (`738d2a21`, 5
  agents) inside this skill's occasion? The body's "every handoff ... is a
  file" says yes; the description ("implementation") says no.
- Coordinating live peer sessions (2 loads) is a real occasion the
  description omits. Does it belong here or in `llm-collab`, which already
  names it?

## Final report

Scripts and outputs: `trash/pilot/subagent-handoffs/`.
**1. Who loaded it.** 14 top-level sessions, 0 sub-agents; 18 load events
(first by slash 3, by tool 11). Nov 8, Dec 6. The skill exists since
2026-11-10: a 26-day window. 12 of 14 prompts named it (`use /subagent-handoffs`
or the slash); 2 were the agent's own pick. No worker sub-agent ever loaded
it: they get the protocol from the collection's `CLAUDE.md`, as designed.

Occasions, my rough classing, one per load:

| occasion | n | sessions |
|---|---|---|
| burn down a list of todos / fixes | 6 | 2f78 d02f 3135 ceec 29047 862f |
| implement a plan or design | 3 | 6307 8a58 cdc9 |
| open-ended improve/refactor loop | 2 | 4de1 a6ea ("aggressively refactor, rename") |
| coordinate live peer sessions, not sub-agents | 2 | 0528 8066 ("appoint you boss of the other agents") |
| design-space exploration (research) | 1 | 2b0c |

**2. Who needed it and did not.** Need = launching an agent with "Do the task
in `*.kb/YYYY-MM-DD-NNN-*.md`", or writing a handoff file carrying
`required-reading`, or a `.kb/CLAUDE.md` with `## Protocol`. Since 11-10:

| session group | n |
|---|---|
| loaded, did handoffs | 13 of 14 (12 briefs, 11 launches) |
| read `SKILL.md` by path, no Skill call, did handoffs (`b3052440`) | 1 |
| unloaded, did handoffs | 0 |
| unloaded, 3+ non-Explore agents, no handoff files (`738d2a21`, read-only reviewers) | 1 |
| named the skill, never loaded, no delegation (`59b55f01`, likely deferred) | 1 |

Before 11-10 (predecessors, not misses): 5 wrote handoff-shaped briefs, 23
ran 3+ agents. Weak: the marker sees only this method's file shapes. Finding:
no missed loads; one load by `Read`, invisible to `fleet.py`.

**3. What each load used** (N=14; floors, markers see writing, not reading).

| section / step | words | loads | marker |
|---|---|---|---|
| Stance | 218 | ? | none; tier-named agent types are the harness default. 1 load (d02f) read the templates, then did the work itself |
| Handoffs are files | 85 | 12 | one-line launch naming a brief |
| One home per fact | 222 | 12 | brief carries `required-reading` (template also does) |
| Layout | 87 | 10 | `.kb/CLAUDE.md` with Protocol written; schema 3 |
| Tense | 70 | ? | none |
| Acceptance (since 12-02) | 73 | 4 | `accepted: coordinator`/`reviewed: user` in a commit; 3 of the 4 loads after it existed, +8a58 |
| 1 Start clean | 24 | 12 | any commit before first launch: very weak |
| 2 Decompose / 4 Brief | 108 | 12 | brief written; 11 before first launch |
| 3 Waves | 35 | 7 | plan edit with `Wave N` and a handoff path |
| 5 Receive | 94 | 11 | `git log/show` after launch (weak); tick 4; fixup/reset 1 |
| 6 Amend | 50 | 2 | `SendMessage` "reread" (862f, a6ea) |
| 7 Resume | 46 | 0 | "Resume the task in" |
| 8 Close | 35 | 4 | `git rm -r *.kb` |
| Pitfalls | 185 | — | index.lock met in 3; write+launch in one response in 8 (the auto-mode pitfall's occasion; auto mode known in 2); cross-repo brief 0 seen; others unmeasured |

Reads (Read or Bash naming the file): `templates/brief.md` 6, `templates/CLAUDE.md` 4,
`claims.kb/` 4, of which 2 (4de1, 29047) were sessions editing this skill.
Procedure reach: 11 of 14 launched and received; 4 closed; 2 never launched
a sub-agent (the peer-session loads); 1 (d02f) used nothing but the templates.

**4. Occasions.** The description's three: "user asks to use sub-agents"
fired 12 (as the skill's name, never as "sub-agents"); "coordinate rather
than implement" 1 (8066); "steps split into independent units" ≤2, cold.
Omitted, observed: burning down a todo list (6, the largest); exploration,
not implementation (1); coordinating live peer sessions (2). The
description says "implementation"; 9 of 14 were not implementing a plan.

**5. Push-down candidates** (sub-occasions, all recognizable without the text):

| text | words | used | bank file |
|---|---|---|---|
| Procedure 7 Resume | 46 | 0/14 | `when/resuming-with-open-handoff-files.md` |
| Procedure 6 Amend | 50 | 2/14 | `when/a-fact-an-open-unit-reads-has-changed.md` |
| Procedure 8 Close + Tense's cleanup clause | ~45 | 4/14 | `when/a-plans-success-criteria-pass.md` |
| Pitfall: work owned by another repo | 22 | 0/14 | `before/briefing-work-owned-by-another-repo.md` |

About 165 words, 12% of the body. Must stay: Handoffs are files, One home,
Layout, Decompose/Waves/Brief/Receive (11-12 of 14 loads); Acceptance, since
every Receive decides it even when only 4 tagged it; Stance, unmeasured and
a ruling; the index.lock and same-response pitfalls (their occasion arose in
3 and 8 loads). Groups: the 2 peer-session loads used Layout and briefs but
no Launch/Receive/Close; the other 12 share the whole core.

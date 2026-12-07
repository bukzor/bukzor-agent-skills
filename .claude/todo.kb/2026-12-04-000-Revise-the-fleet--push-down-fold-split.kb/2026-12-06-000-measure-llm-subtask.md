---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - CLAUDE.md
  - ../2026-12-04-000-Revise-the-fleet--push-down-fold-split.md
  - ../../../llm-subtask/SKILL.md
---

# `llm-subtask`: measure its loads

**Parent:** <https:../2026-12-04-000-Revise-the-fleet--push-down-fold-split.md> (wave 1)

## Problem Statement

Do the measurement unit in `CLAUDE.md` for `llm-subtask`.

Known going in, from `trash/pilot/fleet.py`, unverified: 214 sessions, 1234 words. One measured load used about 280 words. Its description has three occasions; the marker commands are a `subtask ...` and `todo ...` family.

**Scope (only these files):** this file; `trash/pilot/llm-subtask/`.

## Steps

- [x] Find every load (Skill tool call, `<command-name>` record), by month and session/sub-agent
- [x] Class the newest 40 loads' occasions from the prompt before each
- [x] Count sessions that did the skill's work unloaded
- [x] Per-section use markers over each load's tail; reads of `skill.kb/`
- [x] Occasions against the description; candidate push-downs
- [x] Final report, commit

## Decisions

- One event pass (`trash/pilot/llm-subtask/extract.py` -> `events.pkl`), then
  `who.py`, `analyze.py`, `ctx.py`, `bare.py`; outputs `who.out`,
  `analyze.out`. Use is counted per load-file, over everything after its
  first load, as the pilot did.
- Files under `todo.kb/<plan>.kb/` (handoff dirs) count as
  `subagent-handoffs` ground, not this skill's; only top-level `todo.kb/*.md`
  counts as its work.
- Occasions for all loads are classed by a regex heuristic; the newest 40 by
  hand. Loads copied between forked transcripts (same timestamp and
  args) are counted once in the heuristic table.
- Control: each chat/bash marker is also counted in the 400 top-level sessions
  that never loaded the skill, to see which markers are generic habit.

## Open Questions

- `/session-end` names `Skill(llm-subtask)` as a trigger and runs `subtask
  list`, `subtask save` and `todo clear`: the skill's largest loading
  occasion, and not one its description causes. Should the description
  name it, or is it enough that `session-end.md` does?
- Users type `todo gc` (3 loads); the skill defines no `gc`. Is it `todo clear`?
- Users ask `subtask list` for the whole session ("where we started, how we
  got here, what's still pending"); the body defines it as pending work only.

## Final report

All 1153 transcripts, sub-agents included. Classing is mine and rough.
Markers see writing, not reading: each "used" count is a floor.

**1. Who loaded it.** 220 load-files (216 sessions, 4 sub-agents), 239 loads (224 tool, 15 slash); the brief's 214 is the same count by another method.

| month | 07 | 08 | 09 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|
| sessions / sub-agents | 62/1 | 82/3 | 38/0 | 12/0 | 15/0 | 7/0 |
| share of top-level sessions | 54% | 45% | 20% | 26% | 26% | 26% |

Oct-Dec hold few transcripts at all (31, 54, 27), so retention may explain the fall.
Of the newest 40, 8 are one prompt sent to 8 sessions and 3 are fork copies.

| occasion | newest 40, by hand | all, regex, deduped |
|---|---|---|
| user typed a command (`subtask list` 16, `todo gc` 1) | 17 | 48 |
| `/session-end` or `/session-start` chain | 11 | 82 |
| user asked to record work ("file a todo in that repo") | 6 | 45 |
| agent's initiative, about to edit todo files | 4 | 53 |
| the todo system itself under discussion | 2 | -- |

**2. Needed and not loaded.** The work = writing `.claude/todo.md`, a
top-level `todo.kb/*.md` or `ideas.kb/*.md`, running `bin/llm-subtask-*`, or
typing a `subtask`/`todo` command. Top-level sessions doing it:

| loaded | read SKILL.md by path | unloaded after `/session-*` | unloaded, nothing related | unloaded after `subagent-handoffs` |
|---|---|---|---|---|
| 177 | 7 | 19 | 10 | 2 |

31 of 215 (14%): Jul 11, Aug 6, Sep 7, Nov 7. Typed commands nearly always load it (4 exceptions).
Sub-agents: 4 loaded, 9 unloaded. 15 sessions ran `/session-end`, which names this skill, and never loaded it.
Weak quality proxy: `todo.md` writes with a bare `- ` line, 7.2% after a load vs 9.2%.

**3. Use** (220 load-files; groups cmd 46 / initiative 52 / session-end 81 / record 41).

| section | words | used | marker |
|---|---|---|---|
| preamble: tiers, lightest tier | 120 | todo.md 129, todo.kb 69, ideas 12 | tier written |
| `setup:` block (second `---`) | 51 | 7 | ran `llm-subtask-init` |
| Overview | 55 | 197 | artifact read or written |
| Commands, ephemeral | 56 | 48 (41/1/2/4) | typed `subtask prepend/append/pop/list` |
| Commands, persistent | 117 | typed 4 | typed `subtask load/save`, `todo *` |
| Commands, strategic + init | 20 | 37 (7/7/4/19) | ran `llm-subtask-todo` |
| Checkbox Is Load-Bearing | 257 | 141; audit grep 3 | bracketed task written |
| Integration | 120 | 77 | `todo.kb/` link or `## Later` in todo.md |
| Cross-Repo Ownership | 68 | 28 | todo written outside the cwd's repo |
| Nesting | 44 | 50 | indented checkbox written |
| Example: subtask list | 79 | 89 (36/10/33/10) | fenced checklist in chat; 1% in never-loaders |
| Session Lifecycle | 50 | 85, weak | git status/diff on todo.md; 8% in never-loaders |
| Agent Initiative | 28 | 15 | unprompted `subtask save`/`todo clear` |
| Ideas Pattern | 85 | 15 | wrote ideas.kb or ran `llm-subtask-idea` |
| References / Arch. Decisions | 24 / 7 | 0 / 1 | read `skill.kb/reference.kb/*` / `docs/adr/*` |

The three `reference.kb/` files were read 0 times. Groups: the command group
typed 43 and wrote `todo.md` 17; the other 174 typed 9 and wrote it 112.

**4. Occasions.** Fired: commands (48), recording work (45). Unseen: "mid-task questions"; "multi-task work" is not separable.
Omitted: `/session-end` (82, the largest; `session-end.md` causes it); agent edits
to todo files (53, after the 2026-11-20 commit dropped that trigger); `todo gc` (3).

**5. Candidate push-downs** (shares of 220).

- Command family: both lists (173) and Example (79), 252 words, moving together
  -> `when/the-user-gives-a-subtask-or-todo-command.md`. Typed in 24%, fenced list in 40%, at most 60%
  if every session-end load ran them. Keep the `llm-subtask-todo`/`-init` lines: record-work tools.
- Ideas Pattern, 85 words, 7% -> `before/recording-an-idea.md`. Keep Overview's
  `ideas.kb` line: choosing the lightest tier needs it.
- Cross-Repo, 68 words, 13% -> `before/filing-a-todo-about-another-repo.md`.
  Weak: the marker counts compliance, and the case it guards may not be
  recognizable without the text.
- Checkbox audit and inventory locations, 75 words, 1% ->
  `when/auditing-a-file-for-tasks.md`. Rule (58) stays. "Why this matters" (45) is rationale no marker sees.
- `setup:` block, 51 words, 3% -> `before/setting-up-a-project-for-todos.md`.
- Session Lifecycle (50) repeats `/session-*` except the uncommitted-`[x]` line (about 25).
  References and the ADR pointer (31) have no occasion: cut or kept, not pushed down.
- Stays: preamble, Overview (90%), Checkbox Rule, Integration and Nesting
  (writing `todo.md` is 59%), Agent Initiative (it is how "wrap up" is recognized).
  If all of them moved, the body would go from 1147 words to about 670.

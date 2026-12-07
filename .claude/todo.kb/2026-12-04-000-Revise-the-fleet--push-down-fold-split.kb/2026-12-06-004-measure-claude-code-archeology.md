---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - CLAUDE.md
  - ../2026-12-04-000-Revise-the-fleet--push-down-fold-split.md
  - ../../../claude-code-archeology/SKILL.md
---

# `claude-code-archeology`: measure its loads

**Parent:** <https:../2026-12-04-000-Revise-the-fleet--push-down-fold-split.md> (wave 1)

## Problem Statement

Do the measurement unit in `CLAUDE.md` for `claude-code-archeology`.

Known going in, from `trash/pilot/fleet.py`, unverified: 43 sessions and 19 sub-agents, 1560 words. Its sections are distinct jobs (search, cost, rewinding, crash recovery, mining for evidence): count loads per job. It has no bank.

**Scope (only these files):** this file; `trash/pilot/claude-code-archeology/`.

## Steps

- [x] Read required reading, the three claims, the pilot scripts; load the skill
- [x] Script loads, occasions, per-section use, unloaded need (`trash/pilot/claude-code-archeology/`: `scan.py` -> `events.pkl`; `analyze.py`, `detail.py`, `unloaded.py`, `peek.py`)
- [x] Class the newest 40 occasions by hand
- [x] Final report

## Decisions

- Cutoff 2026-12-07T03:00Z: wave 1 (this unit and its siblings) loads the skill by brief; excluded.
- Dedupe: resumed/forked sessions copy history, so 62 load-files share first-load timestamps; deduped on (sub?, first-load ts), keeping the longest. 62 -> 50. Unloaded sessions deduped on first-event ts. The brief's 43+19 is fleet.py's raw split; raw here is 47+15.
- Unit of use is the load-file (session or sub-agent), as in the pilot; use = anything after the first load.
- A Bash command counts only when the tool name is a command word and the command is not `git`/commit text; Write/Edit count only `.py` files outside this repo, so editing `SKILL.md` itself is not "use".

## Open Questions

- `What it cost` holds the library paragraph (43 words, 27/50 loads) that every job uses; is it misfiled rather than a push-down? Moving it is not a push-down and is outside this unit.
- Rewinding is used by loads that also loaded `claude-code-surgery` (2 of 6). Whether it belongs there is a fold question, not measured.

## Final report

Corpus: every transcript under `~/.claude/projects`, sub-agents included, to 2026-12-07T03:00Z.
Markers see tool calls (what was run or written), not reading; every "used" is a floor except where noted.

**1. Who loaded it** (deduped, 50 loads; raw 62):

| month | sessions | sub-agents |
|---|---|---|
| 2026-08 | 19 | 9 |
| 2026-09 | 8 | 4 |
| 2026-10 | 0 | 0 |
| 2026-11 | 5 | 0 |
| 2026-12 | 4 | 0 (+1 undated) |

Occasions of the newest 40, my classing from the last real prompt (rough; one label each; prompts cut at 600 chars):

| occasion | n | e.g. |
|---|---|---|
| why did a past session go as it did | 9 | "llm-must-read-ls never ran this session ... /claude-cod..." |
| find a past session or exchange | 7 | "help me find the chat i had ... about sed over Write" |
| mine transcripts into a record (register, digest) | 6 | "please make a discussions.kb entry for session 7c31..." |
| measure across the corpus for a design decision | 6 | 4 are sub-agents whose brief said "First run Skill(...)" |
| crash/freeze recovery, or revive a closed session | 6 | "our VM crashed in the middle of several claude-code sessions" |
| usage or cost review | 3 | |
| surgery / rewind, co-loaded with `claude-code-surgery` | 2 | |
| other (fleet schema survey) | 1 | |

The user named the skill in about 12 of the 40 (slash or mid-sentence); the rest were agent- or brief-initiated.

**2. Who needed it and did not load it.** Doing its work: a session ran one of its tools (`claude-search`, `claude-branch-*`, `claude-tokens*`, `dead-sessions`, ...), imported `claude_code_archeology`, used the format's fields (`parentUuid`, `isSidechain`, ...) on transcripts, or read a transcript under `~/.claude/projects` with cat/head/grep/jq/python ("raw-parse"; `ls`/`stat` alone excluded, `memory/` and `tool-results/` excluded). Since the skill existed (2026-08-09), deduped:

| | sessions | sub-agents |
|---|---|---|
| strong marker (tool, library, fields, raw grep) | 33 | 5 |
| raw-parse only (~70% precise: 11 of 15 sampled truly read content) | 23 | 11 (2 under a parent that loaded) |
| of these, grepped raw JSONL, which the preamble forbids | 28 | 4 |
| for comparison: loaded | 36 | 14 |

So it loaded in roughly 36 of 69-92 sessions doing its work (39-52%). Unloaded sessions mostly parsed by hand: only 4 ran `claude-search`; 28 grepped the raw files. 8 more loaded late, after already grepping or parsing. 5 of the 50 loads grepped raw JSONL anyway. Unloaded by month (sessions): Aug 26, Sep 20, Oct 2, Nov 3, Dec 5. Whether any did worse for it is unchecked.

**3. What each load went on to use** (of 50):

| section | words | loads | marker |
|---|---|---|---|
| preamble (never grep raw) | 82 | 45 complied (5 grepped) | absence of raw grep after load |
| The tools | 145 | 33 | ran a table command |
| What it cost: tokens | 121 | 2 (of 19 loads since it was added 09-16) | ran `claude-tokens*` |
| What it cost: library para | 43 | 27 | `claude_code_archeology` in a command or a `.py` written |
| Format facts that bite | 379 | 30 | a field name (`parentUuid`, `logicalParentUuid`, `isSidechain`, `compact_boundary`, `subagents/agent-`) in a command, script, or reply. Not a floor: a field can be used without the section |
| Rewinding | 353 | 6 | ran `claude-branch-extract`/`claude-jsonl-truncate` |
| Recovery after a crash | 280 | 8 | `dead-sessions`, `~/.claude/sessions/`, `claude-inventory --sh`, or tmux + `claude --resume` |
| Mining for evidence | 114 | 0 | wrote under `evidence.kb/` or loaded `incident-forensics`; its quote-and-cite habits are invisible to this marker |

9 loads matched no marker. No `skill.kb/`, `reference.kb/` or `templates/` exists; `bin/dead-sessions` ran in 3 loads. 3 sessions Read `SKILL.md` directly (1 unloaded).

Groups: the 33 find/diagnose/mine/measure loads use tools+library+facts; the 6 crash loads use recovery+tools(+facts); cost and rewinding are each a handful. The groups share the tools table, the preamble and the format facts, so they do not share little.

**4. Candidate occasions.**
- Fired: slash/named (~12/40); "a question about a past session" (16/40: why + find); "crash or freeze" (6/40, which includes 1 revive of a closed, not crashed, session); "before parsing ~/.claude/projects" (12/40 mine + measure).
- Fires too seldom: "before parsing" is cheap to evaluate, yet 56 sessions parsed unloaded. The miss is the condition's firing, not its wording; unchecked why.
- Omitted: usage/cost review (3); reviving a closed session (1); rewinding/surgery is reached through `claude-code-surgery`.
- None of the four never fired.

**5. Candidate push-downs** (bank filenames are this skill's own bank, which does not exist yet):
- What it cost, tokens part, 121 words, 2 of 19 exposed loads: `when/asked-what-claude-code-work-cost.md`. The library paragraph (43 words, 27/50) must stay; it serves every job, not cost.
- Recovery, numbered steps, 196 words, 8/50: `after/a-crash-or-freeze-killed-claude-code-sessions.md`. The description's occasion recognizes this from the user's words without the text; keep the two-line intro naming `bin/dead-sessions` if the owner wants the tool discoverable.
- Rewinding, 353 words, 6/50: `when/returning-a-session-to-a-state-the-rewind-picker-will-not-offer.md`. The "file is a forest" fact must stay in Format facts: it is what tells an agent the abandoned state exists, which is how the occasion is recognized.
- Mining, first paragraph (incident filing, ~40 words), 0/50: `when/a-transcript-is-evidence-in-an-incident.md`. The quote-and-cite habits must stay: every find/diagnose load needs them, unmeasured.
- Must stay: preamble (the unloaded raw-grep count is its case), the tools table (33/50), Format facts (30/50, the largest section and among the most used).

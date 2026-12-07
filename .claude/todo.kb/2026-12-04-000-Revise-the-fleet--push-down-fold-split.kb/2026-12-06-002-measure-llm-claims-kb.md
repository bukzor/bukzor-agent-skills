---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - CLAUDE.md
  - ../2026-12-04-000-Revise-the-fleet--push-down-fold-split.md
  - ../../../llm-claims-kb/SKILL.md
---

# `llm-claims-kb`: measure its loads

**Parent:** <https:../2026-12-04-000-Revise-the-fleet--push-down-fold-split.md> (wave 1)

## Problem Statement

Do the measurement unit in `CLAUDE.md` for `llm-claims-kb`.

Known going in, from `trash/pilot/fleet.py`, unverified: 69 sessions, 2930 words, of which "Tools provided" is about 1330. 50 sessions loaded it without `llm-claims`, which it depends on; a trigger for that was added 2026-12-04. Count which of the five tools each load ran. A reader of claim files needs only "The mapping" table: report how many loads wrote no claim file.

**Scope (only these files):** this file; `trash/pilot/llm-claims-kb/`.

## Steps

- [x] Collect every load of `llm-claims-kb` (sessions, sub-agents), with what followed
- [x] Class the newest 40 loads' occasions
- [x] Count sessions doing the skill's work unloaded
- [x] Per-section use markers, tool runs, skill.kb reads
- [x] Final report

## Decisions

- A load is a `Skill` call or `<command-name>` record for `llm-claims-kb`
  or its one-day-old name `llm-claim-ledger-kb` (1 load). Plugin-prefixed
  names count. So 73 top-level sessions, not `fleet.py`'s 69.
- "What followed" is every tool call from the first load to the file's
  end: the body stays in context that long. Long sessions inflate it.
- A tool "ran" only at command position in a Bash segment; a tool named
  in a `grep`, commit message or path does not count. `llm.claims-graph`,
  the graph's old name, counts as graph.
- A claim-file write: Write/Edit to a path matching `claims?.kb/` or
  `claims?.md` (catches `*.claim.kb`), or a body carrying `standing:`.
  For unloaded sessions, stricter: discourse-graph `claims.kb/` writes
  are excluded unless ledger-shaped, and only sessions from 2026-08-09,
  when the skill split off `llm-claim-ledger`, count.
- Scripts: `trash/pilot/llm-claims-kb/{collect,analyze,noload2}.py`;
  data `sessions.json`, per-load markers `rows.json`, classing input
  `occ40.txt`.

## Open Questions

- 27 of the newest 40 loads are in the `bukzor.sandbox` user-study
  repos. Whether those should weigh as much as home-repo loads is the
  owner's call; every share below mixes them.
- 13 top-level sessions read `llm-claims-kb/SKILL.md` with Read/cat
  instead of loading it. Are those loads by another route, or reviews
  of the skill? Not separated here.

## Final report

All transcripts, sub-agents included, 2026-12-06. Regex markers over tool
calls; weaknesses beside each. Shares are of 85 loads (73 sessions, 12 subs).

**1. Who loaded it.** By month, sessions/subs: Aug 35/4, Sep 19/0, Oct 6/0,
Nov 8/7, Dec 4/1, undated 1. Co-loaded: `llm-kb` 34, `llm-claims` 23 (62
never loaded the notation; all but one predate the 2026-12-04 trigger),
`llm-design-kb` 18, `llm-discourse-graph` 10. Newest 40, classed by me from
the last real user prompt, rough:

| occasion | n |
|---|---|
| extend or file a ledger at the user's word | 12 |
| other work, ledger is the record; prompt names no claim ("please do any cleanups you like then commit") | 9 |
| sub-agent brief whose task edits a ledger | 7 |
| review or rule on a ledger ("please review claims.kb") | 6 |
| the notation's or this skill's own design | 6 |

**2. Did its work unloaded** (wrote a ledger-shaped claim file or ran a
tool, since 2026-08-09; floor, sees no read-only need):

| class | sessions | subs |
|---|---|---|
| no other route ("clean miss") | 14 (10 wrote, 2 ran, 2 both) | 5 |
| read `SKILL.md` by Read/cat instead | 13 | 2 |
| sandbox user-study | 6 | 10 (one batch, 2026-12-02, editing `claims.md`) |
| editing the skill itself | 3 | 5 |
| parent had loaded it | -- | 5 |

Clean + sandbox: 20 sessions against 73 loads, about one in five; subs 15 against 12.

**3. Use after load** (writes and commands only, so floors on use of prose;
the window runs to the transcript's end, which inflates long sessions):

| section | words | loads | marker |
|---|---|---|---|
| preamble (`setup:` 118) | 304 | setup 1; bank `ls` 10 of 14 since 11-25 | `uv add`; `ls` in first 3 tools |
| The mapping (table 272) | 379 | wrote 61; read 79 | claim Write/Edit; Read/cat (loose) |
| -- schema / scans | | 60 / 28 | `*.jsonschema` named; `grep standing:` |
| Layout | 516 | 39; theory fields 30; `<slug>/LABEL` 0 | X.md beside X.kb/, ledger CLAUDE.md |
| Claim bodies | 114 | 16 | `[!@bukzor]`/`[!DRAFT]` written |
| Renames | 51 | 17 | `git mv` on a claim path |
| graph / flatten / mentions | 114 / 229 / 223 | 55 / 32 / 49 | ran at command position |
| ownership | 355 | 30 | `--trespass` 22, `--census` 20, `--idle` 6, `--candidates` 3 |
| grounding | 364 | 6 (of 34 since it existed) | ran |
| What this is not | 218 | none | ceiling 10, co-loaded discourse graph |

Distinct tools per load (of five): 0:16, 1:18, 2:18, 3:16, 4:15, 5:2. A run
shows the command, not that its prose was read. **24 loads wrote no claim
file** (20 ran tools only, 4 neither). `skill.kb/` reads: any quality pass
14, standing-honesty 9, confinement 7, graph-health 5; bank 5 of 14 loads
since it existed (writing-a-claim-file 4, editing 3, committing 3,
consolidates 1); `claim.jsonschema.yaml` 44, `policy` 9; `skeleton/` 1.

**4. Occasions.** Maintaining a ledger directory: fired, most loads.
Persisting one to disk: about 3. Asked to draw, graph or check integrity:
0 of 40 by prompt, though graph ran in 55 loads unasked. Omitted but real:
reviewing or ruling on a ledger (6), reading one without writing (24 of
85), a sub-agent's ledger task (7 loaded, 15 missed), the skill's own design
(6). The ledger-root `CLAUDE.md` trigger postdates nearly every load: untested.

**5. Candidate push-downs** (shares of 85, floors):

- grounding, 364 words, 7%: "choosing which claims to rule on next",
  `when/choosing-which-claims-to-rule-on-next.md`; keep its one-liner.
- ownership's `--trespass`/`--idle`/`--candidates` paragraphs, about 155
  words, 26%/7%/4%: occasion is a finding in its output,
  `when/an-ownership-scan-reports-a-finding.md`.
- `setup:`, 118 words, 1 load: `when/a-claims-kb-tool-is-not-installed.md`.
- Layout's `<slug>/LABEL` paragraph, 152 words, 0 loads:
  `before/giving-a-claim-its-own-directory.md`.
- What this is not, 218 words, at most 12%: "a claims directory of unclear
  kind", `when/a-claims-kb-may-be-a-discourse-graph.md`; keep one line.
- flatten's does-not-survive paragraph, 110 words, 38%: occasion is its
  stderr warning. mentions' three-fixes, 46 words, 58%: majority use, weak.

Must stay: the mapping table (61 writers, 79 readers); the intro deferring to
`Skill(llm-claims)`; one line per tool, as choosing one needs its name; the
`VOICE` line; the IMPERATIVE. Groups: writers (61) and tool-only readers (24)
share the table and the tool lines; neither is disjoint from the other.

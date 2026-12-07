---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - CLAUDE.md
  - ../2026-12-04-000-Revise-the-fleet--push-down-fold-split.md
  - ../../../llm-must-read-kb/SKILL.md
---

# `llm-must-read-kb`: measure its loads

**Parent:** <https:../2026-12-04-000-Revise-the-fleet--push-down-fold-split.md> (wave 1)

## Problem Statement

Do the measurement unit in `CLAUDE.md` for `llm-must-read-kb`.

Known going in, from `trash/pilot/fleet.py`, unverified: 16 sessions, 1765 words, no bank of its own. Its description has two occasions (changing a bank; a trigger that misfired). Its "Adoption" section is used once per bank created.

**Scope (only these files):** this file; `trash/pilot/llm-must-read-kb/`.

## Steps

- [x] Find every load (Skill tool, slash, and Read of `llm-must-read-kb/SKILL.md`), by month
- [x] Class the occasion of each load from the prior user prompt
- [x] Count sessions that changed a bank with the skill unloaded
- [x] Per-section use markers after each load; `skill.kb/` reads
- [x] Occasions and push-down candidates; Final report

## Decisions

- A `Read` of `llm-must-read-kb/SKILL.md` counts as a load: 4 of the 20
  load-files loaded only that way, all while working on banks.
- Sections are split by real headings; the `##` lines inside the
  Adoption stanza and the File Format template are folded into their
  sections.
- Scripts and outputs: `trash/pilot/llm-must-read-kb/` (`extract.py` writes
  `events.json`; `use.py`, `noload.py`, `noload_prompts.py`; `loads.txt`).

## Open Questions

- Do body-only edits of an existing entry belong to this skill's occasion?
  The description names adding, retiring, re-scoping; 16 unloaded sessions
  only edited bodies.
- `skill.kb/reference.kb/create-new-trigger.md` (1146 words): read 0 times,
  linked from nowhere live, and names a `/must-read` command that does not
  exist. Delete it, or point the adding-an-entry occasion at it?

## Final report

Corpus: 1153 transcripts, from 2026-07 on (top-level: 125 Jul, 187 Aug, 216
Sep, 32 Oct, 55 Nov, 27 Dec); the skill dates from 2026-05-15, so May-June
is missing. The description took its current form 2026-08-27.

**1. Who loaded it.** 20 load-files: 19 sessions, 1 sub-agent (16 by
`Skill`/slash, matching `fleet.py`; 4 by reading `SKILL.md` only). By the
session's start month, sessions: Aug 7, Sep 6, Nov 5, Dec 1; the sub-agent
Jul. Two pairs are forks of one prompt (ba648ef5/a0ac9ebf, 3135c2df/ceece5eb).

Occasions, all 20, classed by me from the prompt before the load (rough):

| occasion | n |
|---|---|
| user asked for a trigger, saying "must-read" | 8 |
| agent initiative (cleanup pass, session end, a sub-agent's report) | 4 |
| setting up a bank in a new place (skills, a repo, a schema) | 3 |
| redesigning the pattern itself, discussion only | 2 |
| the skill's own upkeep or deploy | 2 |
| a trigger fired at the wrong time (Bash-before-`ls` bootstrap) | 1 |

**2. Who needed it and did not.** Work = Write/Edit under `must-read.kb/`,
or shell mv/rm/mkdir/redirect there; false positives removed by hand.

| session changed a bank... | loaded | not loaded (top / sub) |
|---|---|---|
| added an entry (Write or `cat >`, new or rewrite) | 12 | 12 / 3 |
| renamed or removed one, no add | 2 | 2 (+1 with `llm-triggers` only) / 0 |
| edited bodies only | 1 | 16 / 3 |

Unloaded adds after the 2026-08-27 description: 4 top-level (13528b4c and
9d08bb52 each created a skill's bank) and 3 fleet sub-agents whose parent
had loaded it. Misfire talk, by keyword: 4 sessions (a9fd5254, c8195aac,
6d3bc4ca, 93639e4d), none loaded. Weak: "new" is unchecked against disk.

**3. What each load used** (N=20; markers see writes, not reads: floors).

| section | words | loads | marker |
|---|---|---|---|
| preamble + Innovation | 308 | n/a | none possible |
| Anatomy + Junctures | 150 | 12 | new entry under before/after/when |
| File Format | 123 | 11 | written H1 is `# Before/After/When` (11 of 12) |
| Naming | 130 | 14 | new slug 12; renames 5; `--` alternate 3 |
| Nesting | 49 | 3 | new entry in a topic subdir |
| No aliasing | 181 | 1 | symlink removed (c78bbbb7, where it was written) |
| Composition `procedures.kb` | 74 | 2 | write or move into `procedures.kb/` |
| Scopes | 84 | 3 | `mkdir` of a new bank |
| Adoption (stanza, Schema, Skill scope) | 364 | 5 | CLAUDE.md stanza 2; skill stanza 3; schema 0 |
| When to Use | 158 | n/a | none; 5 prompts ask where a rule should live |
| Relationship to llm-kb | 88 | n/a | none |

H1 conforms in 11 of 15 unloaded adds; too few to read. `reference.kb/`:
0 reads of `create-new-trigger.md`; one sub-agent listed the directory.

**4. Occasions.** "Adding a trigger": fired, 12 loaded adds against 15
unloaded. "Retiring, re-scoping": caused no load; renames came as follow-on.
"A trigger misfired": one load, before the clause existed; the 4 later
cases did not load. Missing: (a) setting up a bank where none is (8 by
acts, 2 unloaded); (b) deciding whether an instruction belongs in a bank,
which "When to Use" answers and 5 prompts ask (821c5c1c: "either
`~/.claude/CLAUDE.md` or `~/.claude/must-read.kb/`").

Groups: entry authoring (Anatomy, Junctures, Format, Naming; ~12 loads),
bank setup (Adoption, Scopes; ~6), pattern design (Innovation, Relationship;
~4). Setup shares Junctures and Naming with authoring; design, the preamble.

**5. Push-down candidates.**

- Adoption, 364 words (21% of body), 5 of 20 loads. Occasion: creating
  or wiring in a bank. `skill.kb/must-read.kb/before/creating-a-bank.md`;
  Scopes (84, 3 of 20) could go along; `setup:` would point there.
- No aliasing, 181 words, 1 of 20, and that one is where it was written.
  Occasion: about to give an entry a second name by symlink or copy;
  recognizable without the text. `before/giving-an-entry-a-second-name.md`.
- Composition, 74 words, 2 of 20. Occasion: a body passes ~50 lines or
  shares method; `when/a-trigger-body-outgrows-its-trigger.md`. File
  Format's ~50-line hint stays as the pointer.
- Stays: preamble, Innovation (what a bank is), Anatomy, Junctures,
  Format, Naming (most loads), "When to Use"'s recognition bullet (what
  may not be gated). Weak: 20 loads, write-only markers.

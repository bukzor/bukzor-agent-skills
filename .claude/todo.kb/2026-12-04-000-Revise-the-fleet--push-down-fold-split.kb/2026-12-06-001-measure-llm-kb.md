---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - CLAUDE.md
  - ../2026-12-04-000-Revise-the-fleet--push-down-fold-split.md
  - ../../../llm-kb/SKILL.md
---

# `llm-kb`: measure its loads

**Parent:** <https:../2026-12-04-000-Revise-the-fleet--push-down-fold-split.md> (wave 1)

## Problem Statement

Do the measurement unit in `CLAUDE.md` for `llm-kb`.

Known going in, from `trash/pilot/fleet.py`, unverified: 117 sessions, 2234 words. It has a bank and quality passes already; its `SKILL.md` also carries a "Tools Provided" section and a creation procedure.

**Scope (only these files):** this file; `trash/pilot/llm-kb/`.

## Steps

- [x] Read the brief, the parent plan, the three claims, `llm-kb/SKILL.md`
- [x] One extraction pass over the corpus: `trash/pilot/llm-kb/extract.py`
      (1153 transcripts, to `events.pkl`)
- [x] Loads by month; occasions of the newest 40: `loads.py 40`
- [x] Needed-but-unloaded sessions: `need.py`
- [x] Section use per load; `skill.kb/` reads: `use.py`
- [x] Final report

## Decisions

- A load is a transcript's first `Skill(llm-kb)` (or old name `llm.kb`);
  14 transcripts loaded twice and count once. Markers are counted from the
  load to the end of the transcript; a second column stops at 60 tool calls.
- Reads of `skill.kb/` files are mapped from their old paths (`SKILL.kb/`,
  `must-read/`, `self-audit.kb/`, `references/`) to today's names.
- "Doing llm-kb's work" excludes kbs another skill governs (`todo`, `ideas`,
  `sessions`, `must-read`, `*claims`, numbered design rungs) and their schemas.

## Open Questions

- Should a project `CLAUDE.md` that requires `Skill(llm-kb)` (mitmproxy,
  `~/.vim`) count as an occasion? It caused 18 of 132 loads.
- The validators are named in `run-quality-passes.md` and
  `cross-references.md` too, and run in more sessions without the skill
  than with it. Which text teaches them is not settled by this data.

## Final report

Scripts: `trash/pilot/llm-kb/*.py`. Each number is a regex over tool calls.

**1. Who loaded it.** 132 loads (119 sessions, 13 sub-agents; 2 by slash).
By month, Jul to Dec: sessions 27, 58, 16, 2, 11, 4; sub-agents 3, 8, 0, 0, 2, 0.
44 came in the same turn as another skill's load (`llm-subtask` 8,
`llm-design-kb` 8, `llm-claims-kb` 7, ...); 18 are mitmproxy "regular
maintenance", whose `CLAUDE.md` requires the skill. Newest 40, classed by
me from the prompt before each, roughly: edit items in an existing kb 9;
create a collection 9 ("scaffold dev-process-design.kb"); project
`CLAUDE.md` requires it 7; restructure or migrate 3; promote a file to a
collection 2; agent made a kb unprompted in a design talk 2; where does
this belong / is llm-kb right 2; schema change, slash, sub-agent brief,
another skill's trigger, reading only, unrelated task 1 each.

**2. Needed, not loaded.** Strong work: wrote a `*.jsonschema.yaml`,
`mkdir`ed a `*.kb`, `mv`/`rm` in a kb, or wrote a kb's `CLAUDE.md`, in a kb
no sibling skill governs. Of top-level sessions doing it, 47 loaded
llm-kb first and 13 after starting; 28 never loaded it but read `SKILL.md`
by path; 43 neither loaded nor read it (37 of those had a sibling kb skill).
Unloaded by month, Jul to Dec: 11, 31, 14, 4, 6, 5; loads fell to 2 in
Oct. Weak work only (an item written into a kb): 75 unloaded, 40 loaded.
Weak spots: upkeep a sibling covers may pass as strong; 18 of the 71 edit
skills in this repo; whether any did worse is unchecked.

**3. What loads used.** N=132, counted to transcript end / first 60 tool
calls. Every marker sees writing or running, so each is a floor for reading.

| section | words | marker | loads |
|---|---|---|---|
| frontmatter `setup:` | ~125 | `uv add ... llm-kb` | 1 / 1 |
| IMPERATIVE + links | 108 | `ls` of its must-read.kb | 126 / 126 |
| Anatomy | 366 | wrote `CLAUDE.md`; roll-up or `X.md` by `X.kb/` (today's fs) | 65 / 48; 83 / 59 |
| Frontmatter Directives, own | 62 | wrote `triggers:` | 3 / 1 |
| ⤷ Content Files | 48 | wrote an item in a non-sibling kb | 70 / 58 |
| ⤷ Schema Files | 94 | wrote a `*.jsonschema.yaml` | 41 / 31 |
| ⤷ Collections | 103 | new kb dir | 66 / 50 |
| Recognizing the Shape | 131 | `mv` into a kb; read promotion files | 37 / 26; 9 / 6 |
| Naming | 72 | wrote a `NNN-` or dated item | 18 / 14 |
| Creating a Collection | 88 | read `creating-a-new-kb.md` | 43 / 36 |
| Reading Collections | 61 | `head -n999` on a kb | 29 / 21 |
| Tools: validate | 132 | ran it | 109 / 86 |
| Tools: validate-links | 314 | ran it; with `--lax` | 71 / 53; 7 |
| References; Methodology | 77; 77 | read reference.kb; llm-kb `docs/dev` | 72 / 59; 3 / 2 |
| intro 57, Decision Points 124, Elaboration 95, When to Use 46 | | none | -- |

149 sessions ran `llm.kb-validate` unloaded; bank files name it too. Reads
by path (globbed reads missed): `after/creating-or-editing-kb-files` 73,
`run-quality-passes` 73, `creating-a-new-kb` 43, `when/editing-a-claude-md` 42,
`before/creating-a-new-kb-collection` 38, `marking-kb-work-done` 26,
`introducing-a-novel-term` 24, quality passes 2-33, reference.kb 2-13;
`writing-or-changing-a-jsonschema-file` 1 (0 of 3 schema-writing loads
since 2026-09-09); `context-over-200k-tokens` 0.

**4. Occasions.** Creating fired (9, plus 2 promotions, of 40). Adding,
renaming, removing fired (12) and is drawn wide: it covers every todo,
session and claim write, which siblings govern. Jsonschema fired as a
prompt once, though 41 loads wrote one. Explaining/repairing fired 3 to 5.
Missing: cascades from sibling skills (44 of 132); a project `CLAUDE.md`
requirement (18, of which 7 wrote in a kb); a sub-agent brief.

**5. Push-downs.** No groups sharing little: all used the bank and wrote items.

- validate-links' DRAFT callout and "Checks three sources", ~210 words;
  `--lax` sweeps 7 of 132. Keep the two invocation lines (not on `PATH`).
  `before/running-a-link-sweep--llm.kb-validate-links--lax.md`.
- `setup:`, ~125 words, 1 of 132: `before/adding-llm-kb-as-a-python-dependency.md`;
  it works around #13005, so the owner decides.
- Methodology kb, 77 words, 3 of 132: author-side; `llm-kb/CLAUDE.md`.
- Creating a Collection's seven steps, ~60 words, 66 of 132 created; the
  bank and reference carry the procedure. Keep the pointer line. Existing
  `before/creating-a-new-kb-collection.md`.
- Schema Files, 94 words, 41 of 132: to existing
  `before/writing-or-changing-a-jsonschema-file.md`, which nobody reads,
  so test that trigger first.
- Stays: the IMPERATIVE (126 of 132); Anatomy, Content Files, Collections
  (half or more); Recognizing the Shape, which is how the occasion is
  recognized; Naming; the validator names. Unmeasured, no proposal:
  Decision Points, Elaboration, When to Use, intro.

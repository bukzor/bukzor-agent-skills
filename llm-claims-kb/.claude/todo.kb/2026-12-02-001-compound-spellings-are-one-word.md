---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - ../../SKILL.md
  - ../../lib/python/llm_claims_kb/ownership.py
  - ../../../llm-claims/claims.kb/design.claims.kb/ownership.py
  - ../../../llm-claims/claims.kb/design.claims.kb/notation.kb/a-backtick-does-not-exempt-a-token.md
  - ../../../llm-claims/claims.kb/design.claims.kb/notation.kb/CLAUDE.md
---

# Ownership scan: one word, whatever its compound spelling

**Parent:** none. This is a standalone brief from a coordinating session, so
the protocol is written out below.

## Problem Statement

The user ruled on 2026-12-02 that the ownership scan must treat `edge-input`,
`edge_input` and `edgeInput` as one word. In their words: "i feel like
underscore shouldn't split ... or at any rate, it should match hyphen; we
interchange them routinely". When camelCase was proposed as the same case
(TypeScript writes `edgeInput`), they answered "sounds right". Coined words
move between prose (kebab-case), Python and C (snake_case) and TS
(camelCase), and the scan has to follow the word across that move.

Today the adapter in `lib/python/llm_claims_kb/ownership.py` disagrees with
itself:

- `spoken()` tokenizes with `[a-z][a-z'-]*`, so `edge_input` reads as the
  two words "edge" and "input".
- `says()` uses `(?<!\w)` boundaries, and `\w` includes `_`. There, the same
  identifier does *not* say "edge".
- `prose()` lowercases before anything else, so a camelCase boundary is lost
  and `edgeInput` reads as "edgeinput".
- The `--candidates` scan has a third regex, `[a-z]{3,}(?:-[a-z]+)*`.

Decided:

- Normalize every compound spelling to its hyphenated form *before*
  lowercasing. Split camelCase at each lowercase-to-uppercase boundary
  (`edgeInput` → `edge-Input`), then rewrite `_` to `-`, then lowercase.
  Apply the same normalization to ontology words, so an ontology written in
  any spelling matches.
- Route all four sites (`spoken`, `says`, `quotes`, the candidates regexes)
  through one normalizing function, so they cannot disagree again.
- The rule changes the adapter only. The law (`design.claims.kb/ownership.py`)
  takes `says` as given and should not change. If it has to, stop and report
  why.
- Record the ruling where the scan's reading rules live, as a sibling of
  BACKTICK_SCOPE: one claim file in `design.claims.kb/notation.kb/`,
  `standing: user`, with an `authority:` that quotes the user words above.
  Choose the label and file name by that directory's conventions. The
  docstrings at the changed sites cite its label, the way `speech()` cites
  BACKTICK_SCOPE.

To settle and report:

- **Measure the fleet, before and after**, as BACKTICK_SCOPE did: the
  `--census` line, and the `--trespass` and `--candidates` counts. Record the
  delta in the new claim, then say which findings appeared or vanished and
  whether each is real or a false positive. Labels are upper snake case, so
  a label in prose will now read as one hyphenated token instead of several
  words. Report whether that moved anything.
- Acronym runs such as `HTTPServer` and `GitHub`: split them or not, by
  whichever choice the measurement favors, and state why in Decisions.

**Scope (only these files):**

- `llm-claims-kb/lib/python/llm_claims_kb/ownership.py`
- `llm-claims-kb/lib/python/llm_claims_kb/ownership_test.py` (new: cover
  `edge-input`, `edge_input`, `edgeInput` and `EDGE_INPUT` as one word;
  plural forms; and a plain word that must not match inside a compound)
- the new claim file in `llm-claims/claims.kb/design.claims.kb/notation.kb/`
- this handoff file

## Protocol (inlined; no CLAUDE.md covers this brief)

- Work from this file and keep it current. **Steps** are checkboxes: mark one
  `[~]` when you start it and `[x]` when it's done, so an interrupted run can
  resume. Record **Decisions** with reasons, and list **Open Questions**.
- Stay inside the file list above. Other work shares this repo and its git
  index: stage and commit only your own paths, and never commit bare.
- Run pytest on the test files you touched, plus `llm-claims-kb-ownership
  --census`. Run everything in the foreground.
- At the end, write a **Final report**: check results, any deviation from
  this brief, and where each result lives. Set `status: done`, make one
  path-scoped commit containing your scope and this file, and reply with this
  file's path only.

## Steps

## Decisions

## Open Questions

## Final report

---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Baseline measurement (`trash/compound/before.*`, gitignored)
- [x] Tests first: `ownership_test.py`, observed red
- [x] Adapter: one normalizer, one tokenizer, all sites routed
- [x] Measure after; attribute each moved finding; acronym variant measured
- [x] Claim file in `notation.kb/`; docstrings cite its label
- [x] Checks: pytest, `--census`, the law's witnesses, ledger graph
- [x] Final report, `status: done`, path-scoped commit

## Decisions

- **Acronym runs stay whole** (`HTTPServer` -> `httpserver`; `GitHub`
  still splits, a lower-to-upper boundary). Measured with the extra split
  `(?<=[A-Z])(?=[A-Z][a-z])`: census, trespass docket and candidates were
  byte-identical to the unsplit run, so the measurement is neutral. The
  tie breaks on what each would misread in the fleet's prose: 0
  acronym-led compounds to separate, against 6 plural acronyms (`ADRs` x5,
  `READMEs`) the split would mangle (`ADRs` -> `ad-rs`), and `ADR` is a
  stipulated word.
- **One tokenizer, not just one normalizer.** The brief routed the sites
  through one normalizing function; they also had three token regexes,
  which disagreed beyond compounds (`spoken` glued `edge--and` into one
  token and kept `owner's` whole; `says` heard `edge` inside `edge-input`).
  `words()` is now the single tokenization (maximal `[a-z]+(-[a-z]+)*`
  runs) and `says()` draws exactly its boundaries, so the sites cannot
  disagree on any input. Candidate counting keeps its >=3-letter filter,
  now applied to the whole token (`candidate_words`).
- Phrase stipulations match across any whitespace (`\s+`), so a phrase
  wrapped across a line break is heard. Moved no finding.
- Ontology words are hyphenated through a `ontology(theory)` helper at
  every adapter site that read `theory.ontology`; `ledger.py` is untouched.
- Claim: `COMPOUND_SPELLING`, `notation.kb/a-compound-is-one-word-in-any-spelling.md`,
  `standing: user`. The user's ruling covers underscore and camelCase;
  extending it to stipulations (from this brief, not the user's quoted
  words), the measurement, and the two adapter choices sit under a
  `[!DRAFT]` callout in the body, per ruling-fidelity.
- The law (`design.claims.kb/ownership.py`) needed no change; its
  witnesses all pass.

## Open Questions

- Three new trespasses await a confinement audit (cull, move, admit,
  uniquify), none charged to work in this brief: `python` (owned by
  `deformalize/.../reader.kb`, said by `purpose.kb`), `extension` (owned
  by `docs/dev/.../extension.kb`, said by `authorship.kb`), `operator`
  (owned by `docs/dev/.../authorship.kb`, said by `adjudication.kb`).
- `bin/llm-claims-kb-graph` fails in `neato -n2` ("missing pos
  information") on the bare `llm-claims/claims.kb` and `llm-kb/claims.kb`
  roots; it renders `llm-claims/claims.kb/design.claims.kb` fine.
  Unrelated to this change; not investigated.

## Final report

Checks, all foreground from the repo root:

- `uv run pytest -q llm-claims-kb/lib/python/llm_claims_kb/`: 69 passed
  (50 new in `ownership_test.py`, each observed red against stubs that
  kept the old behavior).
- `uv run llm-claims-kb-ownership --census`, before -> after:
  `trespasses: 26 over 21` -> `29 over 24`; doubles `1 contending, 1
  inert, 51 foreign` and `imports: 9 idle of 106` unchanged.
- `--trespass`: +3, -0. All three real, attributed: `python` by ontology
  normalization (stipulated `Python` never matched lowercased prose);
  `extension`, `operator` by the shared tokenizer (possessives
  `extension's`, `operator's` that `says` heard and `spoken` missed).
- `--candidates`: own 27 -> 25, cull 14 -> 14. `adr` left (now owned via
  stipulated `ADR`); `fused` fell below the floor (some uses were the
  label `WHY_IS_FUSED`). Labels-as-one-token also trimmed `act`, `guide`,
  `dialect`, `idle` by 1-3 uses each, no row crossing a threshold. So
  labels moved candidates, never trespasses.
- Law witnesses (`python llm-claims/claims.kb/design.claims.kb/ownership.py`):
  all 9 pass. `llm.kb-validate llm-claims/claims.kb`: 97 files, 0 errors.
  `llm-claims-kb-mentions llm-claims/claims.kb`: 0 unresolved. Ledger
  graph of `design.claims.kb`: acyclic. pyright and black: clean.
- The first draft of the claim trespassed (`idle import` in its own
  prose); reworded, census back to 29/24.

Deviation from the brief: one tokenizer as well as one normalizer
(Decisions). Scratch measurements: `trash/compound/` (gitignored).

Results live in:

- `llm-claims-kb/lib/python/llm_claims_kb/ownership.py` (`hyphenated`,
  `words`, `says`, `ontology`, `candidate_words`)
- `llm-claims-kb/lib/python/llm_claims_kb/ownership_test.py`
- `llm-claims/claims.kb/design.claims.kb/notation.kb/a-compound-is-one-word-in-any-spelling.md`

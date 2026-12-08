---
label: COMPOUND_SPELLING
standing: user
authority: "@bukzor 2026-12-02, on whether `_` splits a word: 'i feel like underscore shouldn't split ... or at any rate, it should match hyphen; we interchange them routinely' -- and, offered camelCase as the same case (TypeScript writes `edgeInput`): 'sounds right'"
---

# A Compound Is One Word In Any Spelling

The ownership scan reads `edge-input`, `edge_input`, `edgeInput` and
`EDGE_INPUT` as one word, and none of them says `edge` or `input`.
Underscore matches hyphen, and a lowercase-to-uppercase boundary
matches it too.

A coined word moves between prose (kebab-case), Python and C
(snake_case) and TypeScript (camelCase), and these are routinely
interchanged. A scan that split on one spelling and joined on another
would lose the word exactly where it crosses from prose into code.

> [!DRAFT] agent-authored 2026-12-02, vetoable -- the measurement and
> the adapter choices below.

Stipulations are read the same way, so an ontology written in any of
those spellings owns the word in all of them.

Measured 2026-12-02, fleet-wide, before and after:

- `--census`: trespasses 26 over 21 stipulations become 29 over 24;
  doubles (1 contending, 1 inert, 51 foreign) and imports (9 idle of
  106) unchanged. No finding vanished.
- The three new trespasses are real. `Python`, stipulated capitalized,
  had matched nothing in lowercased prose; now it matches a sibling's
  "into Python". `extension's` and `operator's` were heard as
  possessives by one listening site and missed by another; one
  tokenization now hears both.
- `--candidates`: 27 words to own become 25, culls stay 14. `adr`
  leaves because the stipulated `ADR` now owns it; `fused` falls below
  the floor because some of its uses were the label `WHY_IS_FUSED`. Labels are
  upper snake case, so a label in prose is now one hyphenated token,
  and four more counts drop by one to three uses the same way
  (`IDLE_TEST`, `GUIDE_HOME`, `DIALECT_DECLARED`, `REGRESS_ACT`).

Two choices the ruling left open:

- Acronym runs stay whole (`HTTPServer` is one word). Splitting them
  moved no finding, and the fleet holds no acronym-led compound to
  split, against six plural acronyms (`ADRs`, `READMEs`) a split would
  break apart.
- Every listening site reads one tokenization: maximal runs of letters
  joined by single hyphens. A double dash separates two words and an
  apostrophe drops, so `owner's` says `owner` at every site.

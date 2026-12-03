# skill.kb -- maintenance guide

The manual: one rule per file, for everything past *reading* a ledger.
`SKILL.md` carries only what it takes to read one and points here for
the rest, so an agent that never operates a ledger never loads this
directory.

Single audience, and it is narrow — an agent with a ledger in front of
it and something to do to it. Write for that reader only. The reasoning
behind these rules lives in `../claims.kb/design.claims.kb/`, and mixing the two here
costs the operator tokens they cannot skip.

## What belongs here

`must-read.kb/` — an operation, a propagation obligation, or a writing
discipline: things an agent *does*, each filed under the juncture that
fires it. Format and naming are `Skill(llm-must-read-kb)`. If a reader
can decode a ledger line without it, it belongs there rather than in
`SKILL.md`.

`quality-passes.kb/` — one way a ledger rots per file, in any form it
is kept: the walk, what a finding means, the repair. A pass names no
occasion; the bank does. `quality-passes.md` is its index, and
`procedures.kb/run-quality-passes.md` the sweep that runs them in tiers.

Beside these, `reference.kb/` holds only vocabulary a *reader* needs
and `SKILL.md` links directly — `theories.md` is the sole instance, and
a second one wants justifying.

Directives, not claims. These files carry no frontmatter — no `label:`,
no `standing:`. A directive has no standing to contest; the decision it
implements does, and that decision is a claim in
`../claims.kb/design.claims.kb/notation.kb/`.

## The notation's passes are here

> [!@bukzor] 2026-12-03, sensatim: this skill is everything an agent
> needs to work in the notation, apart from its on-disk serialization,
> and it depends on `Skill(llm-claims-kb)` for nothing. Improving a
> ledger that is not a kb is ordinary work.

The ruling is `SKILL_BOUNDARY`,
`../claims.kb/design.claims.kb/purpose.kb/the-notation-skill-is-whole-without-its-file-form.md`.
A pass that judges the notation is this skill's, its occasions are in
`must-read.kb/`, and its sweep is in `procedures.kb/`. What a directory
of claim files adds -- scans, frontmatter -- is `Skill(llm-claims-kb)`'s,
which extends these passes and runs this sweep first.

## What does NOT belong here

- Notation a reader must decode in place — sigils, statuses, arrows,
  strikethrough -> `SKILL.md`. That is vocabulary, not lookup.
- Why a rule is the way it is -> `../claims.kb/design.claims.kb/`. A sentence of
  rationale is fine where it makes the rule memorable; an argument is
  not, and a rule that needs one is under-stated.

## Filenames name their own trigger

`SKILL.md` does not enumerate this directory; it says
`ls -RF skill.kb/must-read.kb/`. That only works if each filename, read
together with its juncture directory, says when to come read it —
`after/retracting-a-claim.md`, `before/changing-a-claim.md`. A name that
states the topic but not the occasion is a name that never fires, and a
thesis is not an occasion: put the thesis in the body's lead sentence
and spend the filename on the trigger.

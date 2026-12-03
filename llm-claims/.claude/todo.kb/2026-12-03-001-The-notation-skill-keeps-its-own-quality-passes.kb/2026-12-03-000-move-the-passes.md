---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - ./CLAUDE.md
  - ../2026-12-03-001-The-notation-skill-keeps-its-own-quality-passes.md
  - ../../../claims.kb/design.claims.kb/purpose.kb/the-notation-skill-is-whole-without-its-file-form.md
  - ../../../../docs/dev/claims.kb/design.claims.kb/authorship.kb/each-skill-keeps-passes-occasions-and-a-sweep.md
  - ../../../skill.kb/CLAUDE.md
  - ../../../../llm-claims-kb/skill.kb/CLAUDE.md
  - ../../../../llm-claims-kb/skill.kb/quality-passes.kb/CLAUDE.md
  - ~/.claude/must-read.kb/before/writing-agent-facing-instruction.md
---

# Move the notation's quality passes into `llm-claims`

**Parent:** `../2026-12-03-001-The-notation-skill-keeps-its-own-quality-passes.md`
(wave 1; its section "Move the notation's passes here", first three items)

## Problem Statement

The owner ruled (`SKILL_BOUNDARY`) that `llm-claims` is everything an agent
needs to work in the notation, and depends on `llm-claims-kb` for nothing.
Today the passes that judge the notation live in `llm-claims-kb`, so an agent
improving a ledger in a chat or in one file has no pass and no sweep. Your
unit moves them.

The reader to write for: an agent holding only `Skill(llm-claims)`, with a
ledger in a chat or a single file and no frontmatter, no directory and no
`llm-claims-kb-*` command. Each pass you land in `llm-claims` must be usable
by that agent as written.

What to do:

- Create `llm-claims/skill.kb/quality-passes.kb/`, its index
  `llm-claims/skill.kb/quality-passes.md`, and the sweep
  `llm-claims/skill.kb/procedures.kb/run-quality-passes.md`, in the fleet's
  layout. Update "What belongs here" in `llm-claims/skill.kb/CLAUDE.md`, and
  replace its section "Quality passes belong here" with what is now true.
- Split five of `llm-claims-kb`'s passes: `standing-honesty`,
  `ruling-fidelity`, `corollaries`, `confinement`, `smoothing`. The quality,
  what a finding means, and the repair go to `llm-claims`, stated for a
  ledger in any form. What stays in `llm-claims-kb` is what the file form
  adds: the scan command, anything about frontmatter or directories. Each
  remaining file cites the pass it extends, and is deleted if nothing
  remains. `graph-health` and `stamp-freshness` look file-only to me; check,
  and split them too if part of either judges the notation.
- `llm-claims-kb`'s sweep runs `llm-claims`' sweep first. It already runs
  `llm-kb`'s that way; follow that precedent.
- Occasions in `llm-claims-kb/skill.kb/must-read.kb/` that pointed at a moved
  pass point at its new home. Citing `llm-claims` from `llm-claims-kb` is the
  allowed direction.

Leave out, because a later unit owns them: every file under
`llm-claims/skill.kb/must-read.kb/`, `llm-claims/SKILL.md`, and any new pass
or new test (the plan's section "Add what the field session learned"). Move
and restate; add nothing. `llm-claims-kb/SKILL.md` belongs to a sibling
running in parallel. If either `SKILL.md` needs a line changed for your move
to be reachable, say which line in Open Questions.

A second sibling is changing what `+` and `!` mark (the plan
`../2026-12-03-000-Compound-sigils--an-open-question-with-a-held-answer.md`).
Carry `standing-honesty` across with its present meaning; the later unit
rewords it.

**Scope (only these files):** `llm-claims/skill.kb/CLAUDE.md`,
`llm-claims/skill.kb/quality-passes.md`, `llm-claims/skill.kb/quality-passes.kb/**`,
`llm-claims/skill.kb/procedures.kb/**`, `llm-claims-kb/skill.kb/**`, this file.

**Checks:** from the repo root, `llm.kb-validate` and
`llm-kb/bin/llm.kb-validate-links`: no finding that is new with your commits.
Then run `llm-claims-kb`'s sweep, as you left it, on
`llm-claims/claims.kb/design.claims.kb/`, far enough to show every step
resolves to a file that exists; report what it found, and repair nothing in
that ledger.

## Steps

- [x] `llm-claims`: the six notation passes, index, collection guide
- [x] `llm-claims`: the sweep; `skill.kb/CLAUDE.md`
- [x] `llm-claims-kb`: cut passes to file-form extensions; delete what empties
- [x] `llm-claims-kb`: sweep, index, guides, occasions repointed
- [x] checks; sweep run on `llm-claims/claims.kb/design.claims.kb/`
- [x] commit

## Decisions

- `graph-health` split: dangling arrows, rings, dust and redundant arrows
  judge the notation (a one-file ledger meets all four); the drawing, its
  pipeline and lints stay in `llm-claims-kb`. The notation pass gained a
  repair per finding, which the original left implicit; marked `[!DRAFT]`.
  `stamp-freshness` is file-only (`last-updated`, `git log`); untouched.
- `corollaries` deleted from `llm-claims-kb`: only the `<-`/`why:` mapping
  remained, which `SKILL.md`'s mapping table already holds.
- `ruling-fidelity` kept as an extension: `authority:` is frontmatter, and
  `llm-claims/.../before/signing-a-claim.md` (out of scope) still links it.
- `confinement`, `standing-honesty`, `smoothing` kept as extensions: the
  ownership scan and `ontology:`; the `standing:` greps; the kb sweep, the
  drawing and the design-tower questions (`EACH_RUNG`, `REACH`).
- Notation `smoothing` cites the fleet principle `ONE_HOME`, not `llm-kb`'s
  pass, and restates the losses check in one clause.
- Occasions pointing at a pass that kept an extension point at the
  extension (it cites the new home); only `corollaries` was repointed.
- The `llm-claims-kb` sweep runs `llm-kb`'s, then `llm-claims`', then its
  tiers; extension rows run with the pass they extend.

## Open Questions

- [ ] `llm-claims-kb/SKILL.md` lines 66-71: the sweep "runs `Skill(llm-kb)`'s
      first" -- add "and `Skill(llm-claims)`'s"; "the ledger-specific
      additions" should also name the notation passes as `llm-claims`'.
- [ ] `llm-claims/SKILL.md` Theories, the **Confinement** bullet, restates
      `quality-passes.kb/confinement.md`'s five dispositions: two homes.
- [ ] Later unit: `llm-claims/.../before/signing-a-claim.md` should link
      `llm-claims`' own `ruling-fidelity.md`; no occasion in the
      `llm-claims` bank points at the passes or sweep yet.
- [ ] Out of scope: `llm-design-kb/.../run-quality-passes.md` says the kb
      sweep "runs `Skill(llm-kb)`'s in turn" (now both);
      `ownership.py` and `single-ownership-is-always-checked.md` cite the kb
      `confinement.md` (still resolves, via the extension).
- [ ] The kb sweep and graph-health say `bin/llm-claims-kb-graph`; from the
      project root it is `llm-claims-kb/bin/llm-claims-kb-graph`.

## Final report

Checks: `llm.kb-validate llm-claims llm-claims-kb` 142 files, 0 errors;
`llm.kb-validate-links` same 6 pre-existing broken files under
`llm-claims/claims.kb/`, none new.

Sweep on `llm-claims/claims.kb/design.claims.kb/`, every step resolved to an
existing file; nothing repaired. Findings: validate 0 errors; triggers-lint 0;
graph acyclic, 22 components over 104 nodes (dust), 4 `why:` into other
ledgers, none red; mentions 6 unresolved tokens (`COMPOUND_SPELLING` 5,
`VOICE` 1: `L109`); ownership 7 trespasses on this ledger's words, and 1
fleet contention (`carrier`, in `docs/dev`); 47 claims `agent`/`open`; 1 bare
claim with no `why:`/`verify:`:
`ownership.kb/a-stipulation-is-live-when-its-interior-speaks.md`.

Results: `llm-claims/skill.kb/quality-passes.md`, `quality-passes.kb/`,
`procedures.kb/run-quality-passes.md`, `CLAUDE.md`; `llm-claims-kb/skill.kb/`.

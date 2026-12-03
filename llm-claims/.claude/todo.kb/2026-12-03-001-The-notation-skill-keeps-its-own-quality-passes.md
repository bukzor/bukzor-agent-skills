---
managed-by: Skill(llm-subtask)
status: done
---

# The notation skill keeps its own quality passes

**Priority:** High -- an agent improving a ledger outside a kb gets no pass, no
occasion and no sweep today
**Complexity:** Medium -- five passes to split between two skills, then four
additions from a field session
**Context:** 2026-12-03, a session improving the one-file ledger
`docs/dev/claims.kb/generalized-mvc.md` in
`~/repo/github.com/bukzor.sandbox/sandbox-repo.kb/github.com/bukzor-sandbox/bukzor-tea.git`
with the owner. Its commits of that day show each improvement with its reason.

## The ruling

`SKILL_BOUNDARY`, standing `user`:
`../../claims.kb/design.claims.kb/purpose.kb/the-notation-skill-is-whole-without-its-file-form.md`.
`llm-claims` is everything an agent needs to work in the notation apart from
its on-disk serialization. `llm-claims-kb` is what serializing to disk adds.
`llm-claims` depends on `llm-claims-kb` for nothing.

## Problem Statement

`llm-claims` has no `quality-passes.kb/` and no sweep. The passes that judge
the notation sit in `llm-claims-kb/skill.kb/quality-passes.kb/`, and their
occasions there all say "claim files". A ledger in a chat, or in one file on
disk, therefore meets none of them. In the field session the agent signed
derivations `+` for a whole sitting, although
`skill.kb/must-read.kb/before/presenting-claims-to-the-user.md` already holds
the test that catches it: that entry fires on presenting, and the agent was
editing.

## Handoffs

Closed 2026-12-03 (accepted: coordinator, session 29047d18). Commits
5422aca..87ac03d; the handoff files are in `git log -- '*2026-12-03-001*.kb/'`.

- Wave 1:
  - [x] `2026-12-03-001-The-notation-skill-keeps-its-own-quality-passes.kb/2026-12-03-000-move-the-passes.md` -- the first three items of
        the move (aa0faaf; six passes, since the graph's
        findings judge the notation too)
- Wave 2, after that unit and the compound-sigils ruling
  (`2026-12-03-000-Compound-sigils--an-open-question-with-a-held-answer.kb/2026-12-03-000-ruling-and-notation.md`) have landed:
  - [x] `2026-12-03-001-The-notation-skill-keeps-its-own-quality-passes.kb/2026-12-03-001-occasions-and-additions.md` (87ac03d; five new
        occasions, and a third sweep tier for claim freshness)

## Move the notation's passes here

The layout is the fleet's:
`../../../docs/dev/claims.kb/design.claims.kb/authorship.kb/each-skill-keeps-passes-occasions-and-a-sweep.md`.

- [x] Create `skill.kb/quality-passes.kb/`, its index `skill.kb/quality-passes.md`
      and `skill.kb/procedures.kb/run-quality-passes.md`, and update
      `skill.kb/CLAUDE.md`'s "What belongs here" to list them
- [x] Split each of `llm-claims-kb`'s passes that judges the notation. The
      quality, what a finding means and its repair come here, stated for a
      ledger in any form. The scan command and anything about frontmatter stay
      in `llm-claims-kb`, citing the pass here.
  - [x] `standing-honesty.md`
  - [x] `ruling-fidelity.md`
  - [x] `corollaries.md`
  - [x] `confinement.md`
  - [x] `smoothing.md`
- [x] `llm-claims-kb`'s sweep runs this skill's sweep first, as it already runs
      `llm-kb`'s
- [x] Word each occasion in `skill.kb/must-read.kb/` so that it fires for a
      ledger in a file as well as one in a chat
- [x] Remove the one real dependency:
      `skill.kb/must-read.kb/before/signing-a-claim.md` links
      `llm-claims-kb`'s `ruling-fidelity.md`
- [x] Rule on the signposts. `SKILL.md` (its description, and two lines of its
      body) and `skill.kb/must-read.kb/when/the-context-or-session-is-ending.md`
      send a reader to `Skill(llm-claims-kb)` at the moment they serialize. The
      owner ruled 2026-12-03 that a signpost is not a dependency; they stay.
      Recorded in `SKILL_BOUNDARY`

## Add what the field session learned

Four additions, each with the occasion that should fire it. Write the passes
after the split above, so that each lands in its final home.

- [x] New pass, claim freshness: a ledger rots when what it describes moves.
      Walk: run the checks the claims name, and read the ledgers and code they
      cite. Finding: a claim describing a gap since filled, or a plan the build
      diverged from. Repair: restate it in the present, and certify what a check
      now settles. Occasions: before building on a ledger from an earlier
      session, or one you did not write; after a wave of building lands.
      Field instance: the commit "catch up with what is built"
- [x] Standing honesty gains the test that a signature needs a judgment left
      over once the premises are granted. A signed claim with none goes bare,
      and a premise it rested on unnamed becomes an arrow. The test's wording is
      already in `before/presenting-claims-to-the-user.md`; make the pass its
      home and have that entry cite it. Occasions: after writing a batch of
      claims, and before presenting any for a ruling. Field instance: the commit
      "derivations and checkable facts go bare", 22 of 87.
      `2026-12-03-000-Compound-sigils--an-open-question-with-a-held-answer.md`
      changes what a signature may mark; whichever lands second rewords this
      test
- [x] New pass, stated choices: every choice the ledger makes is stated once,
      as a signed claim. Finding: two claims that cite each other, an arrow that
      reads backwards, a "declined alternative" inside a claim that otherwise
      follows from its premises, or several claims that give one reason none of
      them cites. Repair: give the choice its own signed claim, and let what
      follows from it go bare. The same repair lifts tentative modeling choices
      out of a list of classifications. Occasions: a cycle reported by a scan;
      after an edit that adds an arrow; at consolidation. Field instance: the
      commit "name the choices", where `CHECK_BY_REPLAY` and `DOMAIN_MODELING`
      were the unstated two and 22 more claims went bare
- [x] `before/signing-a-claim.md` gains one occasion: the owner approving that a
      claim be recorded is a ruling about the ledger, and the claim keeps its
      own standing. Field instance: `BASIS_FIT`, signed `!` on "those additions
      are good", then un-signed at the owner's correction
- [x] Add the field session to
      `2026-08-08-000-Helper-command-family-bin-llm-claim-ledger.md` as evidence
      for `llm-claims-lint`: a one-file ledger had no scan for unresolved arrows
      or cycles, and the session wrote a throwaway script for both

## Success Criteria

- [x] An agent with only `Skill(llm-claims)` loaded and a one-file ledger to
      improve finds every pass above from the occasions in
      `skill.kb/must-read.kb/`
- [x] `grep -rn 'llm-claims-kb' SKILL.md skill.kb/` returns only signposts the
      owner has allowed
- [x] `llm-claims-kb`'s sweep still passes on this repo's ledgers

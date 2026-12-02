---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - ../../SKILL.md
  - ../../skill.kb/must-read.kb/before/signing-a-claim.md
  - ../../skill.kb/must-read.kb/before/presenting-claims-to-the-user.md
  - ../../skill.kb/must-read.kb/when/you-notice-an-underdetermined-choice.md
---

# Agent claims are not user todos: find what teaches otherwise, and amend it

A standalone handoff from session 8a5881f3 (`Skill(subagent-handoffs)`; no
`CLAUDE.md` covers this file, so the protocol is inline at the end).

## Problem Statement

> [!@bukzor] 2026-12-02, 8a5881f3: agent recommendations are allowed to stand
> on their own merit. agent claims are not user todos

Agents holding a `+` claim (or a `standing: agent` front-runner) keep handing
it to the user as an obligation. Observed 2026-12-02, in two independent
sessions working from these skills:

- "It is still an agent recommendation; the ruling is yours."
- "The ruling is still yours, and the plan proceeds on the assumption you'll
  take it."
- A closing list headed "Two things remain open, both yours", whose first
  item was "The formal-basis ruling ... A word from you turns it into a
  ruling."
- A ledger claim's own text: "The user's ruling picks one of the candidates
  below."

Find the text that produces this, and amend it so it stops. The goal is fewer
words in the skills, not more: prefer deleting or rewording the cause over
adding a prohibition.

One suspect, seen in passing and unverified as the whole cause:
`before/signing-a-claim.md` says "A `+` is not caution but debt: every
agent-signed claim joins the user's next review sweep, to be closed out
there", and three paragraphs later that a `+` is "a resting state, which the
user's veto changes and no signature is owed". Those two disagree. There are
likely others; look for them:

- this skill, `../../../llm-claims-kb/`, `../../../llm-design-kb/`,
  `../../../review-open-questions/`: any text that frames an agent-signed
  claim as awaiting, owed, queued for, or blocked on the user;
- `~/.claude/CLAUDE.md` and `~/.claude/must-read.kb/`: read only. If the cause
  is there, report it and change nothing.

A consumer's ledger also teaches it by example, in
`bukzor-sandbox/bukzor-tea.git` under
`~/repo/github.com/bukzor.sandbox/sandbox-repo.kb/github.com/`:
`docs/dev/claims.kb/decisions.md` ("Every decision is `open` until the user
rules") and the TEA_BASIS claim in `docs/dev/claims.kb/generalized-mvc.md`.
Those are out of scope; name in the report what should change there.

What must survive the amendment: the user may veto or sign any claim at any
time; a `?` still says nobody has judged; a decision that genuinely blocks
work, or is costly to undo, still goes to the user. What goes: the reading
that a `+` is a debt the user must pay, and any instruction to remind them.

Any normative sentence you add is marked where it enters: the ruling above as
`> [!@bukzor]`, your own wording as `> [!DRAFT]` with today's date and
"8a5881f3", vetoable. If this skill keeps its design as a ledger
(`../../claims.kb/`), the ruling is a `standing: user` claim there and the
manual follows it; run that ledger's quality sweep
(`Skill(llm-claims-kb)`) before committing.

**Scope (only these files):** files under `llm-claims/`, `llm-claims-kb/`,
`llm-design-kb/` and `review-open-questions/` in this repo, and this file.

## Protocol

- Keep **Steps** below current as you go, so an interrupted run can resume.
- Record each choice you made under **Decisions**, and what you could not
  settle under **Open Questions**.
- Commit by explicit path (`git commit-files PATH... -- -m ...`); other
  sessions share this index.
- When done: write **Final report** (the causes found, each with its path and
  the quoted text; what you changed; what you left and why), set
  `status: done`, commit, and reply with this file's path.

## Steps

## Decisions

## Open Questions

## Final report

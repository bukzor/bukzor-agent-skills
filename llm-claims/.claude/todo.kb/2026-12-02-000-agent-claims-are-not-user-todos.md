---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Read the required reading and grep the four skills for debt,
      queue, awaiting, and owed framing of `+` / `standing: agent`.
- [x] File the ruling as PLUS_DUTY (`standing: user`) in
      `../../claims.kb/design.claims.kb/notation.kb/`.
- [x] Amend PLACEMENT and the manual to follow it.
- [x] Amend `review-open-questions` and `llm-claims-kb`'s grounding text.
- [x] Quality sweep (validate, triggers-lint, graph, mentions, ownership):
      no finding touches the edited files. The pre-existing ones are not
      from this edit: 6 mentions in COMPOUND_SPELLING and VOICE, the
      `carrier` contention in `docs/dev`.
- [x] Commit.

## Decisions

- PLACEMENT (`standing: user`, 2026-08-10) had its `+` entry rewritten
  instead of struck. The later ruling overrides that one entry, and the
  rest of the cost accounting still holds. `authority:` names the
  override.
- PLUS_DUTY puts the quote in `[!@bukzor]`. The consequences (what survives,
  what goes) are in a `[!DRAFT]` block, because they are this
  session's derivation.
- No new prohibition was added. "never render `+` as pending, awaiting
  ruling, or a sign-off queue" already existed. The fix removes the text
  that contradicted it.
- The SKILL.md core block ("Open claims are debt") was left unchanged; see
  Open Questions.

## Open Questions

- The `llm-claims/SKILL.md` core says "Every claim ... sound, open, or
  retracted. Open claims are debt". That block is copied word for word
  into the user's claude.ai preferences, so editing it here would send a
  change outward. Read with `+` as "open", it is the debt framing again.
  The sigil text above it, "`?` no one's yet", puts `+` on the side of
  claims somebody has judged, so the most likely reading is "`?` is open,
  `+` is not". One possible amendment: "Open (`?`) claims are debt". The
  user has to sync it.

## Final report

Causes found (quoted before amendment):

1. `llm-claims/skill.kb/must-read.kb/before/signing-a-claim.md`:
   "A `+` is not caution but debt: every agent-signed claim joins the
   user's next review sweep, to be closed out there -- refactored away,
   corrected to bare, or ruled `!`." Rewritten: signing is spending, so
   avoid needless signatures, and a `+` then stands on its own merit
   (PLUS_DUTY).
2. `llm-claims/claims.kb/design.claims.kb/notation.kb/settle-at-the-cheapest-judge.md`
   (PLACEMENT, the ledger source of 1): "`+` -- the agent's judgment:
   debt newly issued. Every `+` joins the user's next scan, where it
   must be closed out ... A `+` always adds cost". Rewritten: the `+` is
   in force as written and costs the user nothing unless they look. The
   "needless `+`" item no longer says "issues debt".
3. `llm-claims/skill.kb/must-read.kb/when/you-notice-an-underdetermined-choice.md`:
   "it is the record of a judgment still waiting for the one judge who
   can confirm it." Now: "it records your judgment, not the user's."
4. `llm-claims/SKILL.md`: "`?` and `+` both want the user's eye" became
   "`?` wants an answer; `+` stands until vetoed". The clause "also how
   a `+` graduates" was deleted.
5. `llm-claims/skill.kb/must-read.kb/before/presenting-claims-to-the-user.md`:
   "`?` and `+` want the user's eye for opposite reasons". Its opening
   now says only `?` is an ask, and it cites PLUS_DUTY.
6. `review-open-questions/SKILL.md`, the most likely source of "Two
   things remain open, both yours". It said: "An **open** is anything
   still awaiting the owner's input"; "a stipulation defaulted by an
   agent is a veto still waiting"; "the standing scan ... still answers
   what awaits ruling"; and "Name what stays open". Now an open veto's
   choice "stands on its own merit". The defaulted stipulation is "a
   recommendation, not a ruling". The scan reports "what is open and
   what stands under veto". The close names only the questions that
   stay open.
7. `llm-claims-kb/SKILL.md` (grounding tool), plus the `is_judge`
   comment in `lib/python/llm_claims_kb/grounding.py`: "a judge whose
   ruling everything above is waiting on: `agent`, ..." and "the head
   of the output is what to put to the owner next". Now it reads "a judge
   short of ground", and the head is "where a ruling, whenever one comes,
   carries the most".

Added: PLUS_DUTY,
`../../claims.kb/design.claims.kb/notation.kb/an-agent-claim-stands-on-its-own-merit.md`.

Left as found:

- `llm-design-kb`: no cause found. Its SKILL.md already says "Review
  is a veto point, not a gate".
- `llm-claims-kb/skill.kb/quality-passes.kb/standing-honesty.md`
  already states the ruling ("not a queue that must empty"). It is the
  model the other files now follow.
- `?`-as-debt text (PLACEMENT's `?` entry, `tempted-to-demand-a-proof-route.md`,
  ENTRY_COST): accurate, since a `?` is owed.
- `~/.claude/CLAUDE.md` and `~/.claude/must-read.kb/`: no cause seen in
  the parts read this session (Values, triggers for bash, git,
  documentation, and claims of judgment).
- The SKILL.md core: see Open Questions.

What should change in the consumer (out of scope, bukzor-tea `docs/dev/claims.kb/`):

- `decisions.md` (DECISIONS): "Every decision is `open` until the user
  rules" contradicts the ruling wherever a front-runner exists. A
  decision with a front-runner should stand `agent` on that
  front-runner, and silence should leave it standing. Only a decision
  with no front-runner, or one that blocks work or is costly to undo,
  stays `open` and goes to the user. The title "the questions the user
  rules on" and `stale-when: a decision is ruled` should be reworded to
  match.
- `generalized-mvc.md`, TEA_BASIS: should become `TEA_BASIS+`, resting on
  its front-runner BASIS_SEMANTIC_LAYER. The sentence "The user's ruling
  picks one of the candidates below." should be deleted. If the basis
  choice really blocks the work or is costly to undo, it stays `?`, and
  the text should say why.

---
label: HELD
standing: agent
authority: >-
  the reading the agent of session d92bb7b9 gave the owner on 2026-12-03
  (transcript line 473); the owner asked for it to be applied to that
  session's ledger (line 484), which is a request and no ruling on it.
  The acceptance bullet and the section on standing claims were added
  when it was filed here.
why:
  - a-signed-claim-is-a-stipulation-or-it-is-open.md
  - the-sigil-signs-the-judge.md
  - stipulation-is-a-legal-stop.md
  - agent-fiat-gets-its-own-sigil.md
  - an-agent-claim-stands-on-its-own-merit.md
  - an-open-question-needs-no-new-mark.md
  - open-names-only-the-question-mark.md
  - settle-at-the-cheapest-judge.md
  - ../purpose.kb/every-claim-sound-open-or-retracted.md
---

# A Held Answer Takes a Compound Mark

`+` and `!` sign a stipulation. An open question whose holder works from
an answer is signed `?+` or `?!`, and its text names what would close it.
This is the agent's reading of STIP_OR_OPEN, in five parts:

- **Stipulation.** `+` and `!` sign a claim made true by its signer's
  act: a goal, a definition, a rule, a choice, a plan, an acceptance
  criterion. The owner's testimony about their own state counts, since
  only their word could settle it.
- **Held answer.** `?+` and `?!` sign an open question together with the
  answer its holder works from, the agent's or the owner's. The text
  names what would close it, which is the rule `?` already carries
  (an-open-question-needs-no-new-mark.md).
- **Unheld.** `?` alone is an open question nobody holds an answer to.
- **Temporary stipulation.** A stipulation takes `?+` only when evidence
  would close it, which makes it a bet. One that a later decision would
  merely replace is a plain `+`, since every `+` already stands until
  vetoed (agent-fiat-gets-its-own-sigil.md).
- **Acceptance.** When the user accepts a held answer, it becomes `!` if
  their ruling is the closing event its text names, and `?!` if evidence
  is still owed: they now work from the answer, and nothing is settled.
  Approval to record a claim is neither, and the claim keeps its mark.

The four marks said who stands behind a claim. They had no way to say
"someone holds this, and it still awaits settlement", so a hypothesis, an
estimate or an assessment was signed `+` and then read as decided. In the
ledger where the ruling was made, seven of 43 `+` claims were of that
kind, and one `!` put the owner's name on an argument the owner had only
agreed to have recorded.

The compound spends no glyph. The `?` says the claim is open, and every
scan for `?` still finds it, `grep -nE '[A-Z_][?+]'` included. The second
glyph says whose answer is in use.

## Declined

- **A hypothesis goes bare with its support, or plain `?`.** Bare hides
  that the claim rests on someone's belief. Plain `?` drops the answer,
  and the reader can no longer tell an open question that work proceeds
  on from one that blocks it.
- **Two claims per hypothesis**, the fact `?` and "we proceed on it" `+`.
  It is exact, and it doubles the lines for the commonest case.
- **A fifth glyph.** It would cost every scan a new character, and it
  would say in one symbol what two existing ones already spell.

## How it reads with the standing claims

- the-sigil-signs-the-judge.md: the four glyphs still exhaust the judges.
  A compound adds none: it marks a question no judge has settled, and
  names whose answer is in use meanwhile. Where that claim says `+` is
  the agent's judgment, STIP_OR_OPEN narrows the word to the agent's
  stipulation.
- stipulation-is-a-legal-stop.md: "a finished claim, not an IOU" is now
  true of every `+`, because the IOUs have a mark of their own.
- an-agent-claim-stands-on-its-own-merit.md: a `+` owes the user nothing,
  as before. A `?+` is open, so it owes what `?` owes: it is debt, priced
  by what rests on it, until the event its text names.
- open-names-only-the-question-mark.md: a compound carries the `?`, so it
  is open, and every rule that reads "open" reads it. What the owner has
  not ruled on is then `?`, `?+`, `?!` and `+`.
- an-open-question-needs-no-new-mark.md: that claim declines a mark
  carrying nothing `?` lacks. The second glyph carries whose answer is in
  use, which `?` cannot say.
- settle-at-the-cheapest-judge.md: a held answer is judgment owed, as `?`
  is, with a default to work from, as `+` has. It is cheaper than `?`
  because work proceeds, and dearer than `+` because silence discharges
  nothing.
- how-should-judge-verdict-standing-be-represented-long-term.md: the
  compound is a written value with two coordinates, a holder and whether
  the claim is settled. That is one more written value for that
  question to place, and it leaves the question open.

## Cost

An agent signing a claim now asks one more question: is this true because
I chose it, or because the world is so? The answer is sometimes unclear.
Three such cases were filed, and the owner answered each on 2026-12-04:

- is-an-unchecked-fact-bare-or-held.md (ruled)
- how-is-a-declined-alternative-marked.md (ruled)
- which-glyph-leads-a-compound-mark.md (the owner's held answer)

The Core block in `SKILL.md` is mirrored in the owner's claude.ai
preferences, and the mirror is stale until it is pasted again.

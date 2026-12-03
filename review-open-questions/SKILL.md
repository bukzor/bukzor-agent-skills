---
name: review-open-questions
description: "Agent MUST load before presenting a batch of accumulated judgment calls, approvals, or pending decisions for the user's ruling; when asked to walk through the open questions, vetoes, or decisions in a body of work; when delegated work is about to calcify (merge, promotion, publication) carrying judgment calls no user has ruled on; or when a reply of rulings (confirmations, rejections, amendments) needs adjudicating and filing."
---

# /review-open-questions [scope]

An **unruled** item is anything the owner has not ruled on. Its
species is what silence does: an *open question* has no default, so
silence stays blocked; a *standing recommendation* has one -- the
agent chose, and silence lets the choice stand; a *held open
question* (`?+`, `?!`) has a working answer but no default: work
proceeds on its holder's answer, and silence settles nothing, since
what closes it is the event its text names. Unruled items
accumulate wherever work is delegated: signed claims, design choices
inside a refactor, assumptions a document states as settled. This turn converts them into
rulings on the record. Scope defaults to the current stretch of work.

## One law: the cheapest competent court

Call anything that can settle an unruled item a **court**, and order the
courts by cost: your own license, the record, a check, a witness,
and dearest of all the owner. Each is settled in the cheapest
court competent to settle it, and a settlement from the wrong court
is void both ways: a fact ratified by the owner records a false
judge; a stipulation defaulted by an agent is a recommendation, not
a ruling.

So before presenting anything, exhaust the cheap courts -- expect
them to settle most of the batch:

- **By your own license.** First ask whether anything is unruled at all.
  An act you may already perform -- reversible, in scope, no one-way
  door -- awaits you, not the owner: do it, and report it. Filing it
  as unruled is void exactly as ratifying a fact is, and costs more:
  the entry outlives the act, and every later sweep re-presents it.
- **By the record.** Unruled lists rot, so test against the record, not
  your memory of it: the owner already ruled (cite it), intervening
  work dissolved it, or an existing ruling covers it -- then the real
  question is scope, "does that ruling bind here too?", and is
  presented as such. A silent drop is a ruling you minted. In doubt
  whether the record shows a ruling? It doesn't; the item stays unruled.
- **By check.** Provable or fetchable without judgment: ground it
  yourself, minting what the grounding needs -- the citation, the
  sub-claim, the runnable check. A fact needs a warrant, not a fiat.
- **By witness.** "This reading fits reality" is empirical: attach
  the diff, verify command, or quote, and let it rest under standing
  veto; a signature adds nothing a witness didn't.

> [!DRAFT] agent-authored 2026-12-03, vetoable: this paragraph, and
> every clause on held open questions in this file

A held open question names its own court, and that court is usually
evidence: close it there when the evidence is cheap, and never ask the
owner to rule on it -- a hypothesis the owner ratifies is a fact with
a false judge. It reaches the owner only when its text names their
ruling as the closing event, or when much rests on an answer whose
evidence is dear: the question is then "proceed on this answer, or
buy the evidence first?", a call on cost, not on truth. A `?!` is the
owner's own working answer: report it, never ask about it.

A kill is presented, not just performed: the owner audits the sweep
only through the kill list, and their context is empty there too.
One entry per kill, concrete twice over -- first the item in plain
words, as the owner would meet it (what was at stake, what they
would have been asked), never the codename the work coined for it;
then the settlement legible in place: the ruling's operative words
quoted, the check's one-line result shown, the change inlined as
before/after. The register citation rides along, but a hash or a
path is an address, not evidence -- the entry must convince by
itself. A kill the owner cannot verify from its own entry is void
like any wrong-court settlement: it returns to the batch.

What survives every cheaper court is the owner's jurisdiction:
stipulations -- value choices, scope, one-way doors -- usually the
minor residue of the unruled items they came from. However small the
residue, it still wants the walkthrough: long work accretes
vocabulary the owner never adopted, and the rebuild into plain
language is half the product.

## The owner's court

The ruling is the one output no agent can produce; the owner's
attention is the budget, and their context is empty -- they have been
skimming, which is why these are unruled. Spend accordingly:

- **Cluster grain.** Group survivors into the handful of real
  decisions, never the item inventory: a cluster earns a section when
  the owner could reject it wholesale and the rejection would mean
  something. Item-grain review manufactures fatigue wearing the
  costume of consent.
- **Order by priors**, each section leaning only on those before it.
- **Lead with the tally:** swept N, the record settled M, grounding
  dissolved most of the rest, H held open questions stay open on a
  working answer, K decisions remain. The kill list
  itself goes below the decisions: it is audit trail, not payload,
  and must not stand between the owner and the rulings.

Then one section per decision. Composing this turn is asking the
user questions, and your trigger bank's entry for that juncture
governs the form. Sweep-specific on top of it: say what silence
does for each item, in its species' terms. Below the sections come
the audit lists: the kills, then the leftovers that are NOT
decisions, each with why: unforced, a work item, a fact already
stated, a held open question awaiting the event that closes it (say
whose answer is in use and what that event is).

## The reply is a new sweep

Adjudicate it under the same law; its items sort into the same
courts:

- **Pointers to prior art** are fetchable evidence -- cheap court.
  Follow each BEFORE answering the point that cites it; mark where it
  changed your answer.
- **Questions** are new open questions: answer every one, including the
  rhetorical-looking ones; a counter-question is a ruling deferred,
  so re-present its decision once answered.
- **Rationales** are warrants, often stronger than yours: file them
  into the work, credited.
- **Principles** -- rulings often arrive as universals, not picks:
  apply the principle back to this batch and show the picks it
  entails, and file it where it governs -- never a devlog.
  Entailments beyond the batch in hand are proposals: wait for the
  call to action.
- **Rulings** -- confirmations, rejections, partial ones included,
  amendments -- are the owner's court's output: file each in the
  substrate's own register, only on the owner's word. Nothing
  graduates by inference or silence; a partial rejection filed as a
  confirmation destroys the finding. Distinguish "rejects the
  decision" from "rejects your phrasing" -- the latter is a failed
  witness: re-present it, don't relitigate.

Name the questions that stay open -- the next sweep's list -- then close with the
amended plan, compactly; execute on go.

## Registers

Rulings land in whatever register the work already keeps: claim-ledger
signings (`Skill(llm-claims)`: an accepted claim re-signs `!`, or
`?!` when it is a held answer whose evidence is still owed),
file edits, an ADR, a todo entry. The skill assumes none.

Where the register is files, it is also the *presentation* medium --
the asking law's file register -- and the owner rules by editing in
place: the verdict, plus marginalia in their own words wherever a
rationale is worth keeping.

In place means the address where each survivor will live: a new claim
in the ledger whose ontology admits it (`standing: agent`), a question
beside its theory (`open`) -- never a review-shaped register minted for
the occasion. Staging has an owner already: the diff is the batch's
scope, its file list drives the walkthrough, rejecting wholesale is
reverting it, and reconciliation complete is the merge. A separate
staging register buys none of that and bills the fold -- every claim
moved home after ruling. When the review outlives the diff, the
standing scan (`grep -rHE '^(standing|holder):'`) still answers what
is open, whose answer is held, and what stands as a recommendation:
the sigil is the review state, wherever the claim sits.

Then adjudicate those edits rather than merely accepting them. A
schematic edit the register's schema forbids is a ruling all the
same: implement what it means in the register's own terms, and say
plainly where you declined the literal form, and why.

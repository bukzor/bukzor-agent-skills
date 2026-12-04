---
label: DESIGN
standing: agent
ontology:
  - skill
  - manual
  - design
  - decision
  - chat
  - agent
  - user
  - ledger
  - claim
  - theory
  - prior
  - label
  - sigil
  - status
  - standing
  - stipulation
  - premise
  - arrow
  - warrant
  - judge
  - check
non-claim-tokens:
  - AB
  - CD
  - SKILL
  - XY
stale-when: a design that is not this notation's -- a second skill's commitments filed here
---

# The design, as a ledger

`design.claims.kb/` records what this skill commits to, in the notation the
skill teaches: one claim per file, carrying its label and its standing.
`SKILL.md` and `skill.kb/` are the manual; this is the reasoning behind
the manual, and the place to argue with it.

Read `notation.kb/` to understand or change a design decision. Read
`stance.kb/` and `purpose.kb/` when the question is whether the design
is still aimed at the right thing.

## Theories

Claims are grouped by the vocabulary they need, not the topic they
touch. Each collection is a **theory**, defined by the claim file
beside it -- `stance.md` defines `stance.kb/` -- which stipulates the
ontology, names the priors in its `why:`, and states the staleness
condition. A claim may use only the words its theory admits, its
priors' and this file's among them (`Skill(llm-claims)` § Theories).
This file is that shape one level up: the ledger is itself a theory,
and nests the same way at any depth.

```
stance ──► purpose ──► good-smells ──► notation ──► ownership
              └─────────────────────────────────────────┘
              └──► structure ─ ─ ─ ─ ─ ─ ─ ─ ─ ─► (notation's explicit-form)
```

| Theory | Holds | Stale when |
|---|---|---|
| `stance` | what terminates a regress; what a distinction earns | a stopping point that is a truth rather than an act |
| `purpose` | the invariant, the cost it must beat, the rung it occupies | a competitor that is a better notation rather than none |
| `structure` | the reasoning a ledger records, free of any notation | a claim in force that no derivation, check or act closed |
| `good-smells` | criteria any claim notation can be judged against | a ledger written and read by tools |
| `notation` | the decisions this notation actually made; its sub-theory `explicit-form` is a proposed notation that writes `structure` out field by field | an inference relation cheap enough to check at entry |
| `ownership` | who may say a stipulated name; the law's findings and repairs | a shipped scan enforcing a rule no claim states |

`structure` was read off the notation in use on 2026-12-04, so nothing
cites it yet but `notation.kb/explicit-form.md`. It is meant to sit before `notation`: a mark is judged by
what it projects from the structure.

The chain runs one way and the direction is the point: a criterion is
stated before the design it judges, and a decision cites its criterion
rather than restating it. `notation` is the theory most likely to be
wrong; it and `ownership` are the two `skill.kb/` is downstream of -- a
change in either is a change to the manual.

`good-smells.kb/` is the only one large enough to want a roll-up as
well; `good-smells.md` carries it under the defining claim, stamped.
The rest fit in `ls`.

## Standing

```bash
grep -rl 'standing: open' design.claims.kb/   # nobody has stood behind it
grep -rl 'standing: agent' design.claims.kb/  # agent-signed, veto invited
```

Most of `good-smells.kb/` is `open`: extracted from a single design
conversation, and only partially exercised by the one second instance
so far (prototype.llm-stet, 2026-08-08). The `agent` set is the one
worth a periodic scan, since each entry is a judgment made on the
user's behalf that the user may never have read.

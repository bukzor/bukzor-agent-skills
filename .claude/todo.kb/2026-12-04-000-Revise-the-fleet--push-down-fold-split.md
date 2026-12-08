---
managed-by: Skill(llm-subtask)
status: not-started
---

# Revise the fleet: push down, fold, split

**Priority:** Medium
**Complexity:** Medium per skill; the measurement comes first
**Context:** 2026-12-04, session 29047d18 (`llm-claims-structure`). The owner
ratified `SHARED_NEED` and ruled `OCCASION_SPLIT` that day, then asked for a
todo to revise this repo by them.

## The brief

> [!@bukzor] 2026-12-04, 29047d18
> Let's file a todo to revise bukzor-agent-skills along these lines:
>
> - "push down" content, according to LOAD_COST
> - consider folding skills together, according to SHARED_NEED
> - consider splitting skills, according to OCCASION_SPLIT

The three claims are in `../../docs/dev/claims.kb/design/authorship/`:
`the-invoker-pays-for-every-token.md`,
`a-skill-body-holds-what-all-its-occasions-share.md`,
`a-skill-splits-where-its-occasions-share-little.md`. What lies under all
three is `EFFICIENCY`, `../../docs/dev/claims.kb/design/principles.kb/carry-only-what-the-work-uses.md`.

> [!DRAFT] agent-authored 2026-12-04, vetoable: everything below. A first
> pass from section sizes and descriptions; one load is measured.

## What this pass presumed

> [!@bukzor] 2026-12-04, 29047d18
> more, the occasions for a skill may be wrongly defined or over-defined
>
> I think where you're not being careful is which things you're presuming to
> be correct.
> Essentially everything is fallible. So finding certainty will require
> discussion.
> multiple agreemments between skills, claims count as evidence but not proof.

Every candidate below rests on these, and none was tested:

- **Each description lists the skill's occasions correctly.** It was read as
  given. A description can name an occasion the skill should not load at,
  miss one it should, or draw one too wide. One was widened by this very
  session on 2026-12-03 (`llm-claims`: "reading, editing or improving a
  ledger"), on one agent's judgment.
- **A section's size is what an occasion needs of it.** Word counts stand in
  for need. Which sections a load uses was observed once.
- **The skills that exist are the right units to start from.** Each fold and
  split is argued from today's boundaries.
- **Agreement among claims is support.** The fold of `review-open-questions`
  leans on `COURTS` and `DOMAINS`, both agent-signed, and on its own
  resemblance to `llm-claims`. Texts written by agents who read each other
  agree cheaply.
- **The three rules are right.** `SHARED_NEED` is a day old and has been
  applied to nothing.

So the items below are candidates to discuss with the owner, one skill at a
time, and not a work list.

## Which presumptions to resolve, and when

A presumption is resolved only when a decision turns on it, and in the
cheapest way that settles it. Sorted that way:

- Pushing text down inside one skill is right whatever the skill boundaries
  turn out to be, and is undone by moving a file back. It turns on that
  skill's occasions and on what its loads used, and on nothing else above.
- A fold or a split turns on all five, and is costly to undo. It waits.
- Whether the rules are right is tested by using them once and looking for
  the refuter each names.

So: a pilot on one skill, push-down only, `llm-claims` proposed. Its
occasions are settled with the owner and its loads measured; the other
skills' presumptions stay unresolved until their turn.

## Pilot: `llm-claims`, measured 2026-12-04

Every transcript under `~/.claude/projects`, sub-agents included. The
scripts are scratch, `trash/pilot/{loads,use,occ,noload}.py`. A marker counts
a session that *wrote* that notation after the load; what a session only
read is not measured, so each share is a floor.

Who loaded it, of 127 top-level sessions that used the notation:

| session | n | wrote claim files | wrote a ledger in chat |
|---|---|---|---|
| loaded `llm-claims` | 28 | 20 | 15 |
| loaded `llm-claims-kb` alone | 50 | 38 | 7 |
| loaded neither, wrote claim files | 39 | 39 | 5 |
| loaded neither, chat ledger only | 10 | 0 | 10 |

These counts are not deduplicated: a resumed or forked session copies its
history into a new transcript, and the archeology unit found 62 raw loads
to be 50 distinct ones. Read every count in this plan before 2026-12-06 as
up to a fifth too high.

So the skill loaded in 28 of 127. Whether the other 99 did worse for it is
unchecked. All of them predate the description's 2026-12-04 widening.

What the 31 loads (28 sessions, 3 sub-agents) went on to write:

| section | words | loads that wrote it |
|---|---|---|
| Claim Ledger (core) | 306 | 20 |
| Sigils | 398 | 20; the compound marks 1, being two days old |
| Arrows | 64 | 22 |
| Statuses and retraction | 197 | `certified` 15, strike 13, `(todo)` 3 |
| Theories | 429 | 21, of which 15 in chat |
| Commentary | 101 | 13 |
| Commands | 176 | 8, each on a user's `claim *` command |

16 of the 31 also loaded `llm-claims-kb`; 19 touched claim files. 15 read at
least one bank entry; the four most read are `before/writing-a-claim`,
`signing-a-claim`, `writing-an-arrow` (12 each) and
`presenting-claims-to-the-user` (10). 13 of the 31 predate the bank's first
recorded read, 2026-08-24.

Occasions, as the agent classed each load from the prompt before it
(a rough reading, one label per load): a ledger kept as files, 14; a ledger
in chat, at the user's word, 6; a formalizing pass, 5; the skill's own
upkeep, 4; the agent's own initiative on churn, 2.

Pushed down 2026-12-06, at the owner's go-ahead; `SKILL.md` 1774 words to
1597:

- [x] Commands: names and definitions both go to
      `when/the-user-gives-a-claim-command.md`. The owner, 2026-12-06,
      sensatim: names without definitions are the worst of both, and the
      occasion is recognized by form, a pseudo-command `claim ...`
- [x] `(todo)`: the body keeps the example and one line; placing and
      dropping it is `before/marking-a-claim-decided-but-unbuilt.md`
- [x] Tested 2026-12-06 by a fresh agent given two `claim` commands and
      an unbuilt decision: it read both new entries at their occasions and
      placed the `(todo)` and the `certified` line correctly
- [ ] Theories' last third and Sigils' second-rendering paragraph: these
      rest on where reading ends and writing begins, which the measurement
      does not see. Unruled

## Handoffs

- Wave 1, measurement, changing no skill:
  - [x] `2026-12-04-000-Revise-the-fleet--push-down-fold-split.kb/2026-12-06-000-measure-llm-subtask.md` (cad1a63)
  - [x] `2026-12-04-000-Revise-the-fleet--push-down-fold-split.kb/2026-12-06-001-measure-llm-kb.md` (c512392)
  - [x] `2026-12-04-000-Revise-the-fleet--push-down-fold-split.kb/2026-12-06-002-measure-llm-claims-kb.md` (385041a)
  - [x] `2026-12-04-000-Revise-the-fleet--push-down-fold-split.kb/2026-12-06-003-measure-llm-design-kb.md` (38484f9)
  - [x] `2026-12-04-000-Revise-the-fleet--push-down-fold-split.kb/2026-12-06-004-measure-claude-code-archeology.md` (1268cbb)
  - [x] `2026-12-04-000-Revise-the-fleet--push-down-fold-split.kb/2026-12-06-005-measure-review-open-questions.md` (0fd93cb)
  - [x] `2026-12-04-000-Revise-the-fleet--push-down-fold-split.kb/2026-12-06-006-measure-llm-must-read-kb.md` (9f27971)
  - [x] `2026-12-04-000-Revise-the-fleet--push-down-fold-split.kb/2026-12-06-007-measure-subagent-handoffs.md` (236e325)
  All eight accepted 2026-12-06 (accepted: coordinator): each is a
  measurement, and changed no skill. Read across them:

  | skill | did its work unloaded | candidate push-down, words of body |
  |---|---|---|
  | `llm-subtask` | 31 of 215 sessions | 480 of 1150 |
  | `llm-kb` | 71 against 60 loaded; 28 of the 71 read `SKILL.md` by path | 480 of 2230 |
  | `llm-claims-kb` | 20 sessions against 73; 15 sub-agents against 12 | 1090 of 2930 |
  | `llm-design-kb` | 19 against 19, since late August | 215 of 1160 |
  | `claude-code-archeology` | 33 to 56 against 36 | 700 of 1560 |
  | `review-open-questions` | 15 found, likely 30, against 34 | 290 of 1410 |
  | `llm-must-read-kb` | 15 adds against 12 | 620 of 1765 |
  | `subagent-handoffs` | 0 | 165 of 1410 |

  - Seven of eight have a load gap, and in four it is as large as the
    loads. The pilot's finding is the fleet's.
  - A description is one of several things that load a skill. `/session-end`
    is the largest loader of `llm-subtask` (82 of 220) and loads
    `llm-design-kb` and `review-open-questions` too; `/align`, a project's
    `CLAUDE.md`, a sub-agent's brief and a sibling skill account for more.
    No description names these, and sub-agents miss most often.
  - Agents read `SKILL.md` by path in place of loading it: 28 sessions for
    `llm-kb`, 13 for `llm-claims-kb`, 7 for `llm-subtask`.
  - No skill's loads fall into groups that share little. Nothing here
    supports a split.
  - Text nothing reads: `llm-subtask`'s three `reference.kb/` files, 0
    reads; `llm-must-read-kb`'s `create-new-trigger.md`, 1146 words, 0
    reads; `llm-kb`'s `before/writing-or-changing-a-jsonschema-file.md`,
    1 read against 41 loads that wrote a schema.
  - The units deduplicated forks differently, and every use marker sees
    writing and not reading. The counts compare within a report better
    than across them.

- Wave 2, moves. The owner, 2026-12-06, accepted three recommendations:
  move every candidate under a quarter of loads used whose report does not
  mark it weak; repair the load gap with triggers in the skeletons and by
  naming `/session-end` and sub-agent briefs as routes; delete the text
  nothing reads.
  - [x] `2026-12-04-000-Revise-the-fleet--push-down-fold-split.kb/2026-12-06-010-move-llm-subtask.md` (df12880; 1234 words to 1074)
  - [x] `2026-12-04-000-Revise-the-fleet--push-down-fold-split.kb/2026-12-06-011-move-llm-kb.md` (4832808; 2234 to 1840)
  - [x] `2026-12-04-000-Revise-the-fleet--push-down-fold-split.kb/2026-12-06-012-move-llm-claims-kb.md` (ca42dc6; 2930 to 2031)
  - [x] `2026-12-04-000-Revise-the-fleet--push-down-fold-split.kb/2026-12-06-013-move-llm-design-kb.md` (50876fc, 403a799; 1158 to 1019)
  - [x] `2026-12-04-000-Revise-the-fleet--push-down-fold-split.kb/2026-12-06-014-move-claude-code-archeology.md` (c2cb4a0; 1560 to 950)
  - [x] `2026-12-04-000-Revise-the-fleet--push-down-fold-split.kb/2026-12-06-015-move-llm-must-read-kb.md` (b78b535; 1765 to 1570)
  - Tested 2026-12-06: a fresh agent per skill, given one situation per
    moved entry, read every one of the 18 entries at its occasion and
    answered from it. Loading `llm-claims-kb` also loaded `llm-claims`, by
    the frontmatter trigger of 2026-12-04
  - Closed 2026-12-06 (accepted: coordinator). Commits 9ff9049..d7d2d02;
    the six move files are in `git log -- '*2026-12-06-01?-move-*'`. The
    wave 1 reports stay until the owner has ruled on what they left open
  - Four of the six agents ran `git stash` in the shared tree; one commit
    lost half its paths to it and the coordinator made the rest (403a799)
  - No unit for `review-open-questions`: both its candidates are marked
    weak. None for `subagent-handoffs`: 118 words qualify, and the bank
    stanza they would need costs 70
  - Left for the owner: `llm-subtask`'s command family, `llm-kb`'s Schema
    Files, `llm-claims-kb`'s flatten and mentions paragraphs,
    `llm-must-read-kb`'s Adoption (5 of 20, exactly a quarter)
- Found while briefing: `docs/dev/adr/2026-08-27-000-Skill-load-triggers-live-in-the-description--not-in-project-frontmatter.md`
  removed 82 project directives, as unconditional. `llm-subtask`'s share of
  sessions fell from 45% in August to 20% in September. The triggers added
  this week are conditional, which that record allows; `when: reading or
  writing a claim` restores a load it removed on purpose. No trigger is
  given to `llm-kb`, whose body follows that record
- Met on the way. Fixed 2026-12-07 on the coordinator's initiative:
  `claude-code-archeology`'s description names a cost question;
  `llm-design-kb`'s documented `cp` copies `claims.jsonschema.yaml` too;
  `llm-must-read-kb`'s two todos name `SKILL.md` instead of the deleted
  `create-new-trigger.md`. Outside this repo, uncommitted in `~`:
  `claude-tokens --help` prints its usage, and the delegation entry gained
  a `[!DRAFT]` bullet, "name the skills the work falls under"
- The `design.claims.kb` naming is settled: the owner ruled 2026-12-07
  that theories are plain directories, and this repo's ledgers moved
  (`llm-claims-kb/.claude/todo.kb/2026-12-07-000-Theories-are-plain-directories.md`)
- Folds and splits (sections 2 and 3): no report supports a split

## Rulings, 2026-12-07

> [!@bukzor] 2026-12-07, 29047d18, sensatim

- The 2026-08-27 record and the 2026-12-04 ledger-root triggers both
  stand. `llm-kb` gets no trigger
- `llm-must-read-kb`: editing an entry's body is outside its occasion
- `subagent-handoffs`: widening its description to delegated work of any
  kind is tentatively accepted, and not applied here. The skill is being
  rewritten by session 31fbe1b1 (`llm-collab-review`); its report,
  `2026-12-06-007-measure-subagent-handoffs.md`, is kept for that session
- `llm-subtask`: the command is `todo gc` (remove what is no longer
  relevant), not `todo clear`. `subtask list` covers the whole session:
  where it started, what is done, what is pending
- The reports' questions about how to weigh the data and about unchecked
  harm are closed as recorded
- Ledger layout: `llm-claims-kb/.claude/todo.kb/2026-12-07-000-Theories-are-plain-directories.md`

Unruled: the fold of `review-open-questions`; the held-back push-down
candidates; two project `CLAUDE.md` files that still declare `llm-kb`
(`~/.vim`, mitmproxy). The other seven reports are removed (`git log --
'*2026-12-04-000-Revise*.kb/'`).

## The move threshold, derived

> [!DRAFT] agent-authored 2026-12-07, 29047d18, vetoable. Replaces the
> "quarter of loads" used in wave 2, which was a guess.

From `~/.claude/docs/dev/claims.kb/attention-costs.kb/cost-structure.kb/what-adding-a-token-actually-costs.md`:
a token entering with `R` turns left costs `w + h*R` (measured blend: 1.86
+ 0.1 * 24.7 = 4.33). A passage of `W` tokens in the body pays that on
every load. As a bank entry it pays it for its filename (`F`, about 15
tokens) on every load, and on the share `p` of loads that use it, for the
passage again plus one extra turn, which rebills the context `C` at `h`.
Move when

    p < (W - F)(w + hR) / (W(w + hR) + hC)

`C` is assumed 60k, not measured. At h = 0.1 the line is 7% for 100 words,
21% for 300, 41% for 750; at Fable's h = 0.025 it is 14%, 36%, 59%. Where
the read shares a turn the agent would take anyway, `hC` is zero and
nearly everything longer than a filename moves. Not priced: a missed read
(0 of 18 in the wave-2 tests), and what unread text does to attention.

## 0. Establish the occasions, then measure

- [ ] For each skill, say what its occasions should be, from what the skill
      is for and from the loads that happened, and settle that with the
      owner. The description is then corrected to match, before anything is
      counted against it

- [ ] For each load of a skill in past sessions, find what the session was
      doing when it loaded and which sections it went on to use
      (`Skill(claude-code-archeology)`). A load nobody needed and a need
      that loaded nothing are both findings. Every figure below but one is
      an estimate

## 0b. Audit the occasions themselves

> [!@bukzor] 2026-12-04, 29047d18
> more, the occasions for a skill may be wrongly defined or over-defined

All three lines below take a skill's loading occasions as given, and the
first pass read them off the descriptions clause by clause. So the
occasions are checked first, each skill's against the loads step 0 finds:

- [ ] **Wrong:** a clause that fires where the skill is not needed, or that
      never fires where it is
- [ ] **Over-defined:** several clauses that are one occasion, or a clause
      naming an occasion that arises inside the work and belongs in the
      skill's own bank. `llm-design-kb` lists five clauses and
      `review-open-questions` four
- [ ] **Missing:** a load the description did not cause, which the agent
      reached some other way

The counts of occasions in sections 1 to 3, and the groups drawn from
them, stand only as far as this audit leaves them.
`../../docs/dev/claims.kb/design/authorship/descriptions-are-triggers.md`
is the rule a description is held to.

## Where the words are paid, measured 2026-12-06

Top-level sessions that loaded each skill, over all 1145 transcripts
(`trash/pilot/fleet.py`), times today's body. The product is the order to
work in: three skills pay more than the other twenty together.

| skill | sessions | body, words | sessions x words |
|---|---|---|---|
| `llm-subtask` | 214 | 1234 | 264k |
| `llm-kb` | 117 | 2234 | 261k |
| `llm-claims-kb` | 69 | 2930 | 202k |
| `llm-design-kb` | 70 | 1158 | 81k |
| `claude-code-archeology` | 43 | 1560 | 67k |
| `llm-collab` | 152 | 434 | 66k |
| `review-open-questions` | 35 | 1483 | 52k |
| `llm-claims` | 28 | 1600 | 45k |
| `llm-discourse-graph` | 33 | 951 | 31k |
| `llm-must-read-kb` | 16 | 1765 | 28k |
| `llm-sessions` | 42 | 561 | 24k |
| `subagent-handoffs` | 14 | 1412 | 20k |
| `formalize` | 11 | 1011 | 11k |

The rest are under 6k each. A body's size today stands in for its size at
each past load, which it was not.

## 1. Push down, by LOAD_COST

Text moves to the tier that loads least often and still reaches the agent
that needs it: from a description into the body, from the body into a file
gated by an occasion. A body keeps what every one of its loading occasions
needs.

> [!@bukzor] 2026-12-04, 29047d18, correcting the agent's "whatever its body
> holds, its one occasion needs"
> non sequitur; fixed: whatever its body holds, its one occasion *should* need

> [!@bukzor] 2026-12-04, 29047d18, correcting the agent's "it has nowhere to
> push that text down to, the repair is to cut it"
> this is mistaken. there are "sub-occasions" and the repair may be to create
> a must-read.kb

So a skill with one loading occasion is checked too. Its work has
occasions of its own, which arise after it loads, and text that only one of
them needs goes into a `skill.kb/must-read.kb/` entry named for it.
`formalize` already does this, with
`when/independent-verification-is-wanted.md`. Text that no occasion needs
is cut.

Several occasions, a large body, few gated files:

- [ ] `llm-claims`, 1721 words. Its occasions share the Core block, what each
      mark means, and arrows, about 670 words. Statuses (200), Theories
      (430), Commentary (102) and Commands (177) each go behind the occasion
      that needs them
- [ ] `llm-claims-kb`, 2790 words, 4 gated files. "Tools provided" is 1332
      words on five commands, each used at its own occasion
- [ ] `llm-kb`, 2192 words. "Frontmatter Directives" (525) and "Tools
      Provided" (452) serve only some of its four occasions
- [ ] `llm-must-read-kb`, 1726 words, 15 sections, no gated files: the skill
      that defines occasion-gating does not use it
- [ ] `claude-code-archeology`, 1517 words, no gated files. "Rewinding" (352)
      and "Recovery after a crash" (279) each serve one occasion
- [ ] `llm-subtask`, 1199 words, 12 sections, no gated files. Measured once,
      this session: `subtask list` used the command list and the example,
      about 280 words

One loading occasion each, so read for the occasions inside the work:

- [ ] `subagent-handoffs` (1358), `formalize` (963), and the rest of the
      single-occasion skills

Descriptions are the dearest tier, 918 words read by every session:

- [ ] Check each description holds only what decides whether to load.
      `llm-design-kb` (68 words) and `review-open-questions` (66) are the
      longest

## 2. Consider folding, by SHARED_NEED

Two skills whose loading occasions need mostly the same text are one skill.

- [ ] `review-open-questions` into `llm-claims`: its occasions need the
      marks. Planned in
      `../../llm-claims/.claude/todo.kb/2026-12-04-001-Fold-review-open-questions-into-llm-claims.md`.
      Folded, `llm-claims` has seven occasions in three groups (keep a
      ledger in a chat; work on one that exists; get rulings), and what the
      three share is the whole of the slimmed body
- [ ] `llm-claims` and `llm-claims-kb`: maintaining a ledger directory needs
      everything reading a ledger does. The owner ruled on their boundary
      (`SKILL_BOUNDARY`), not on whether there are two
- [ ] `llm-sessions` into `llm-subtask`: already an idea,
      `../../llm-subtask/.claude/ideas.kb/2026-05-22-000-fold-llm-sessions-into-llm-subtask.md`
- [ ] `llm-must-read-kb` and `llm-triggers`, its design successor (86 words)

## 3. Consider splitting, by OCCASION_SPLIT

A skill whose loading occasions fall into groups that share little or
nothing.

- [ ] `llm-collab`. Coordinating with live sessions, and writing an ADR or
      devlog entry: the second needs nothing the first does. Its body is 355
      words with a bank, so the gain is in routing, not in load.
      `../../docs/dev/adr/2026-09-19-000-llm-collab-owns-peer-session-coordination.md`
      bears on it
- [ ] `llm-claims`, folded: does not split. No group's shared need is
      minimal; the smallest share is a third

## Success Criteria

- [ ] For each skill revised, the share of its body a typical load uses is
      measured before and after, and rises
- [ ] The words every session reads (names and descriptions) do not grow

# Sub-agent handoffs for revising the fleet: push down, fold, split

Each file here is one sub-agent's unit of work toward the parent plan,
`../2026-12-04-000-Revise-the-fleet--push-down-fold-split.md`. It carries both directions of the handoff: the coordinator's
brief, then the agent's own record and report. Belongs here: work one agent
can finish in one sitting (≤60 min), scoped to named files.

## Protocol

1. The agent works from its file and keeps it current: **Steps** as
   checkboxes, `[~]` on starting one and `[x]` on finishing it;
   **Decisions** with reasons; **Open Questions**; at the end a **Final
   report**. `status:` stays `open` while it works; at the end it sets
   `status: done`, commits its file, and replies with the path only.
2. While open, a later instruction is an in-place edit of the brief, and the
   message is just "reread PATH". Once done, the file is a frozen record.

## Every agent, every task

- Read first: `~/.claude/CLAUDE.md`, the repo's `CLAUDE.md`, then the
  brief's `required-reading:`.
- Scope is your handoff file and your own scratch directory,
  `trash/pilot/<skill>/` at the repo root. Sibling agents and the user's
  other sessions run concurrently; edit nothing else, the parent plan
  included.
- Commit only your handoff file, with `git commit-files PATH -- -m MSG`.
  Never commit bare; never stage another path. On an `index.lock`
  collision, retry. Don't push.
- Run everything in the foreground; never end your turn waiting on a job.
- The brief is the coordinator's; edit only your own sections.

## A measurement unit

Wave 1 units are all this one job, on one skill each. They change no skill.

The owner will decide, per skill, what its loading occasions should be and
which text moves out of its `SKILL.md`. Your report is the evidence for
that discussion. The rules being applied are three claims; read them:
`../../../docs/dev/claims.kb/design.claims.kb/authorship.kb/a-skill-body-holds-what-all-its-occasions-share.md`,
`../../../docs/dev/claims.kb/design.claims.kb/authorship.kb/a-skill-splits-where-its-occasions-share-little.md`,
and LOAD_COST beside them (`ls` that directory for it). The worked
example is the parent plan's section "Pilot: `llm-claims`, measured".

Load `Skill(claude-code-archeology)` before parsing any transcript. The
pilot's scripts are `trash/pilot/{loads,use,occ,noload,fleet}.py`: copy
what helps into your scratch directory and adapt it there. They show how a
load is found (a `Skill` tool call, or a `<command-name>` record) and
how harness-injected user text is filtered.

Report these five things, as tables where they are counts:

1. **Who loaded it.** Sessions and sub-agents, by month. Then each load's
   occasion, classed from the last real user prompt before it, one label
   per load; say that the classing is yours and rough. Over about 40
   loads, class the newest 40.
2. **Who needed it and did not load it.** Define what doing this skill's
   work looks like in a transcript (the files it governs being written,
   its commands being typed, its tools being run), and count sessions that
   did so with the skill unloaded. This was the pilot's largest finding.
3. **What each load went on to use.** For every `##` section of
   `SKILL.md`: its words, and the number of loads that used it. State
   your marker for "used" per section. A marker that sees writing and not
   reading gives a floor; say so. Also count reads of each file under the
   skill's `skill.kb/`, `reference.kb/` or `templates/`.
4. **Candidate occasions.** The description's occasions against the ones
   observed: which fired, which never did, which real ones it omits.
5. **Candidate push-downs.** A section, or part of one, that a minority
   of loads used and that has an occasion an agent can recognize without
   the text: name the words, the share, and the bank filename it would
   take. Also name what must stay and why.

What the pilot learned, which your candidates must respect:

- Section size predicted use badly; the largest section was among the
  most used. Propose from the counts.
- Whatever an agent needs to recognize an occasion stays in the body. A
  family of commands is recognized by its form (`claim ...`), so the
  list of names moves together with the definitions, or not at all.
- A session that needed the text and never loaded it matters more than
  spare words in a load.
- Everything here is evidence and none of it is proof. Mark each number's
  weakness beside it, and do not recommend a fold or a split; where the
  loads fall into groups that share little, report the groups.

The Final report is at most 80 lines. Quote a user's prompt only where a
label needs the example, and no more than a line of it.

## A move unit

Wave 2 units each move named text out of one skill's `SKILL.md`. For these
the scope rule above widens: your scope is that skill's directory and your
handoff file. `~/.claude/skills/*` symlink into this repo, so an edit is live
at once.

> [!@bukzor] 2026-12-06, 29047d18, sensatim: move every candidate that under
> a quarter of loads used and whose report does not mark it weak; delete
> the text nothing reads; give the skeletons a trigger.

Your brief lists the moves. The evidence for each is the wave 1 report it
names; read its Final report, items 3 and 5, and no further.

- A move is a move. The text arrives in its new file as it was, apart from
  an H1 restating the trigger and at most one sentence naming the occasion.
  Add no rule, and improve no wording on the way.
- The destination is an entry in the skill's own bank,
  `skill.kb/must-read.kb/{before,after,when}/`. Load `Skill(llm-must-read-kb)`
  for the format and for how a slug is chosen. The filename in your brief
  is a proposal; a better name for the occasion is yours to pick.
- Where the skill has no bank, create one, and put the canonical
  IMPERATIVE stanza near the top of `SKILL.md`, verbatim from
  `llm-must-read-kb/SKILL.md`, "Skill scope".
- What an agent needs to recognize the occasion stays in the body. Leave
  one line there when the filename alone would not be found: a tool's name
  and what it answers, a term a reader will meet. Never leave names
  without their definitions; a family recognized by its form needs only
  the form.
- Afterwards `grep -rn` the repo for references to what moved (a section
  title, a path, a phrase another skill quotes) and repoint the ones inside
  your scope. List the ones outside it in Open Questions.
- Change the `description:` only where your brief says to.
- Files already dirty or untracked when you start are someone else's.
- Finish with `llm.kb-validate` and `llm-kb/bin/llm.kb-validate-links` (run
  by path) on the skill's directory, with no new errors, and
  `(cd llm-claims-kb && uv run pytest -q)` if you touched that skill.
- Stage paths as you go; commit your scope and your handoff file with
  `git commit-files PATHS -- -m MSG`. `git add` a new file by its path
  first.

The Final report gives `wc -w SKILL.md` before and after, each move as
"section -> file, words", anything in the brief you did not do and why, and
is at most 40 lines.
- Never `git stash`, `git checkout -- PATH` or `git restore`: siblings' uncommitted edits are in the same tree. To compare with the state before your change, read `git show HEAD:PATH`.

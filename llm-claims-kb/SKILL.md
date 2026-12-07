---
name: llm-claims-kb
description: "Claim ledger kept as files. Agent MUST load when maintaining a ledger directory (*.claims.kb/, or bare claims.kb/ in a scope that supplies the subject), when asked to persist a claim ledger to disk, or when asked to draw, graph, or check the integrity of one."
---
--- # workaround: anthropics/claude-code#13003
# [!DRAFT] agent-authored 2026-12-04, 29047d18, vetoable: 50 sessions loaded
# this skill without the notation it maps; the description's signpost did not
# bring it in.
triggers:
    - read: Skill(llm-claims)
---

> **IMPERATIVE:**
>
> Your FIRST action when this skill loads MUST be:
> `Bash("ls -RF skill.kb/must-read.kb/")`
>
> That listing is an index of triggers: each filename names the occasion to
> read it. Walk it while planning, before ANY action, and read every entry
> whose trigger matches the work at hand — `before/` entries must be read
> *before* the action they name, not alongside it.

# llm-claims-kb

The file form of a claim ledger. The notation -- labels, sigils,
arrows, policy, governance -- is `Skill(llm-claims)` and is not
restated here; this skill maps it onto a directory.

## The mapping

| In chat | On disk |
|---|---|
| one claim, one line | one claim, one file (`kebab-case.md`, named in prose) |
| label + sigil | `label:` + `standing:` frontmatter, the sigil spelled out: `bare`, `open` (`?`), `agent` (`+`), `user` (`!`); a held open claim, `?+` or `?!`, is `open` plus `holder:` `agent` or `user` |
| a struck label, `~~XY~~` | `verdict:` -- present only where a judgment took the claim out of force; the strike says that much, the word says what they ruled |
| `<-` arrows | `why:` -- file-relative paths; never a copied sigil, standing lives at the definition site |
| `-- certified(CHECK)` | `verify:` |
| `(todo)` on the label (decided, not yet built) | `todo:` -- boolean, default false; dropped when the state lands, the label never moves |
| the user's words, quoted | `> [!@bukzor] <address>` in the body, quoting the owner *sensatim* (rather than verbatim) at that address (`<session>#L<n>` or an owner commit), never paraphrased; the agent's own composition is `> [!DRAFT] <address>`, naming the callouts it derives from |
| restating a label | editing the file; the git diff's `-` is the strikethrough |
| a theory | a claim like any other -- `<theory>.md`, carrying `ontology:`, `non-claim-tokens:` and `stale-when:`, beside the `<theory>/` directory its words admit; `why:` are its priors |
| indentation | the tree: what a theory's directory holds is nested under the claim naming it, at any depth |
| `claim list` | `ls`; the standing scan is `grep -rH '^standing:' <name>.claims.kb/`, recursive so theories answer too; the verdict scan is `grep -rl 'verdict:'` |

Schema: `jsonschema/claim.jsonschema.yaml`. Link or copy it next to
each ledger and `$ref` it from the ledger's one schema, which governs
every plain directory inside. A theory whose claims are imperatives
(conventionally `technical-policy.kb/`) changes schema, so it keeps the
suffix and binds `jsonschema/policy.jsonschema.yaml` -- the claim schema
plus `force:` (RFC 2119), whose `#force` anchor is borrowable alone.

A claims.kb is a `.kb` written in the notation: `Skill(llm-kb)`'s quality
passes and maintenance rules apply to it wholesale, and so do
`Skill(llm-claims)`'s passes, which judge the notation in any form. The
passes in `skill.kb/quality-passes.kb/` here add what a directory of claim
files needs: the scans, and the fields. Before committing a batch of
claims, run the sweep, `skill.kb/procedures.kb/run-quality-passes.md`,
which runs `Skill(llm-kb)`'s and `Skill(llm-claims)`'s first.

## Layout

One rule, every level: `X.md` beside a directory `X/` defines that
theory, `X.md` alone is a claim of the theory it sits in, and `X/` alone
is a prefix on the names of what it holds. So the ledger's top file is
both roles at once -- the defining claim and the prose roll-up, one
file, claim frontmatter over roll-up prose, carrying the poset and the
scan commands -- and a theory holds theories the same way it holds
claims, without limit. That slot is the exception to `Skill(llm-kb)`'s
frontmatter-free roll-up: its validator checks the roll-up against the
collection's own schema where one exists, because in a ledger the
roll-up is a claim. Each `CLAUDE.md` keeps only what a claim cannot:
where a new file goes.

> [!@bukzor] 2026-12-04, 29047d18, sensatim: the `CLAUDE.md` at a
> ledger's root carries triggers: reading or writing a claim
> loads `Skill(llm-claims)`, and writing one loads this skill.

A session handed a path into a ledger meets no skill description, and
39 past sessions wrote claim files with neither skill loaded. A new
ledger starts from `skeleton/claims.kb/CLAUDE.md`, which carries them.

> [!@bukzor] 2026-12-07, 29047d18, sensatim: the claims schema governs
> a claims kb and everything within it that is not a kb, so a ledger has
> no `.kb` inside it unless the schema changes there. A sub-kb that is
> not meant as claims is allowed, per `Skill(llm-kb)`.

So a theory's directory is plain, and needs no schema file of its own.
A `.kb/` inside a ledger says the type changes: a theory of imperatives,
or a collection that holds no claims, each with its
`X.jsonschema.yaml` beside it. This is the ledger's exception to
`Skill(llm-kb)`'s rule that what elaborates `X.md` goes under `X.kb/`.

> [!DRAFT] agent-authored 2026-12-07, 29047d18, vetoable

Ledgers written before this ruling have `X.kb/` on every theory, with a
schema stub beside it. Read those as theories, and add no new one in
that form. The tools read both. The migration is
`.claude/todo.kb/2026-12-07-000-Theories-are-plain-directories.md`.

The ledger's name follows its scope: `<name>.claims.kb/` where a
subject token is needed, bare `claims.md` + `claims.kb/` inside a scope
that already supplies the subject -- a source's `sources.kb/X.kb/`,
say. Third case: the children of a bare `claims.kb/` take bare subject
tokens -- `claims.kb/design.md` + `claims.kb/design/`, never
`claims.kb/design.claims.kb/` -- because the container already supplied
the word "claims" and a name repeats no token its container supplies.

A claim may take a directory of its own, `<slug>/LABEL.md`: `skill.kb/must-read.kb/before/giving-a-claim-its-own-directory.md`.

An **open theory** has its `.md` like any other: `standing: open`, and
no `ontology:` yet. It stipulates no words, so its claims are confined
to what the theories above it admit, and it renders and is cited
`LABEL?` until someone defines and signs it. A directory with no `.md`
beside it is never a theory, and a theory whose claims need no words of
their own belongs in its parent.

On disk a theory costs a directory and a header, so the
split-for-the-reader move (`skill.kb/reference.kb/theories.md` in
`Skill(llm-claims)`) is even cheaper here than in chat:
auxiliary theories that simplify a citing theory's claims are
encouraged, not exceptional.

## Claim bodies

Derive before extracting. The record is the cheapest court for a
candidate claim: read what the priors already entail and cite it;
file only what the instance adds beyond them, with `why:` naming
those priors and `authority:` the instance.

A body is cold text -- read to argue with, not on every load -- which is
what makes how it is written worth rules. They are the notation's, and
they fire when you write one, not when you load this:
`Skill(llm-claims)`'s `skill.kb/must-read.kb/before/writing-a-claim.md`.

The file form adds one. The owner's voice appears only as
`> [!@bukzor] <address>`, an agent's only as `> [!DRAFT]` (`VOICE`); a
paraphrase in the owner's voice is a misattribution however close.

## Renames

A label, filename, or theory is load-bearing at every reference.
Renaming one: `git mv` the file (both paths in the commit), sweep
every `why:` and prose reference in live files -- historical records
(devlogs, ADRs) keep the old name as provenance -- then re-run
`bin/llm-claims-kb-graph` and the schema validation before committing.

## Tools provided

All but `llm-claims-kb-graph` are console scripts installed by the
`llm-claims-kb` package (`uv add llm-claims-kb` -- if one is missing, `skill.kb/must-read.kb/when/a-claims-kb-tool-is-not-installed.md`);
called by bare name below, on `$PATH` once installed. All of them read
the ledger through `lib/python/llm_claims_kb/ledger.py`.

### bin/llm-claims-kb-graph

Purpose: see the shape of the argument, and catch the three ways a
file-per-claim ledger rots silently -- a `why:` that points nowhere,
claims that never joined the graph, a citation cycle.

Recommended: run it after any rename, and before committing a batch
of new claims. Reading a ledger you did not write, run it first.

```bash
bin/llm-claims-kb-graph <name>.claims.kb                 # every claim, clustered by theory
bin/llm-claims-kb-graph <name>.claims.kb --level theory  # the poset of collections alone
```

It renders an SVG under `$TMPDIR/ledger-graphs/<date>/` and prints
the path, leaving the `.dot` beside it. `llm-claims-kb-dot` is
the emitter underneath, if you want the DOT on stdout.

How to read the drawing, and the rots it catches:
`skill.kb/quality-passes.kb/graph-health.md`.

### llm-claims-kb-flatten

Purpose: hand the ledger to a chat that has no files -- claude.ai, a
colleague, another model. It prints the whole ledger as
`Skill(llm-claims)`'s one-line-per-claim form on stdout, so the
directory travels as a paste.

```bash
llm-claims-kb-flatten <name>.claims.kb            # the ledger, as one text
```

Every structural thing the directory carries comes back as notation:
`standing:` and `holder:` as the trailing mark, `verdict:` as a strike through the
label that sigil signs, `why:` as `<-` arrows whose targets wear their
own sigils, `verify:` as `-- certified(CHECK)`, the tree as
indentation, and prose cites of claim files as the labels those files
carry. Siblings come in `why:` order, so a claim's premises are above
it as well as outside it.

Three things do not survive the trip, and the tool says so on stderr:
a `why:` that resolves to no file, a defining claim that stipulates no
`ontology:`, and two labels `grep` cannot tell apart -- once the paths
are gone, labels are the only handle the reader has. A `why:` into
another ledger survives as its label, read from the file it names --
that crossing is the theory import, and an import that rendered as a
path would be verbose exactly where it is load-bearing. A citation
naming something that is no claim -- a schema, a todo -- has no label
to show, and keeps its path.

### llm-claims-kb-mentions

Purpose: catch a claim whose prose names a label its theory never
imported -- a citation the reader is told to resolve and cannot.

```bash
llm-claims-kb-mentions                      # the whole fleet
llm-claims-kb-mentions <name>.claims.kb     # findings in one ledger
```

A mention resolves if the label is in the same ledger or in a theory
this one imports, transitively -- a defining claim's `why:` is that
import. Every label-shaped token that does not resolve is reported,
whether or not any ledger defines it: a typo'd or unledgered citation
is the case the scan exists to catch, so fleet membership is a hint on
the finding -- "defined in X" -- and never a gate. Quotation is no
exemption either; a backticked label is a label (BACKTICK_SCOPE).

What silences a token is the declaration, not the guess: list it in
the scope's `non-claim-tokens:`, the frontmatter dual of `ontology:`
(NON_CLAIM_TOKENS, NON_CLAIM_FIELD). A list covers the declaring
theory's interior, and reachability wins -- the list is read only
where a token resolves to nothing, so a listing cannot silence a live
citation.

A finding has three honest fixes, and the tool chooses none: import
the theory that defines the label, stop reaching for it -- usually by
naming the file, which the sentence often already does -- or declare
it no citation, which costs one line, once, visibly.

### llm-claims-kb-ownership

Purpose: report where the fleet's stipulations and the licensing law
disagree -- the word two theories both claim, the word a neighbour
says without license, the import nobody uses -- and propose which
words are worth owning at all. The law itself is the ownership
theory, `../llm-claims/claims.kb/design.claims.kb/ownership.md`, whose
`ownership.py` this tool imports and runs: the scan adapts the fleet
to the law and reports, and defines nothing of its own.

```bash
llm-claims-kb-ownership              # every double stipulation, judged
llm-claims-kb-ownership --trespass   # owned words said by unlicensed siblings
llm-claims-kb-ownership --idle       # the idle-import adjudication queue
llm-claims-kb-ownership --candidates # what to own, and what to release
llm-claims-kb-ownership --census     # the one-line summary
```

The default scan judges each double by how the two stipulators
relate. Two in one ledger contend: two owners for one word, an error
charged to both entries, which fails the exit because only a person
can decide -- which entry loses the word, or whether it is too coarse
for both. `skill.kb/quality-passes.kb/confinement.md` is how to choose.
A nested pair is inert, since the
outer entry owns and the inner restates it. A pair in different
ledgers is out of jurisdiction -- namespaces are per-ledger -- and is
counted, never reported.

`--trespass` is the law run over the corpus: an owned word said by
one of the owner's own siblings, with no import to license it,
grouped per stipulation and ranked by force. It is a queue, not an
error list -- every finding has four honest repairs (cull, move,
admit, uniquify) and the scan picks none of them; the same audit
chooses.

### llm-claims-kb-grounding

Which claims rest on the weakest ground, most-depended-on first, for choosing what to rule on next: `llm-claims-kb-grounding <name>.claims.kb`. Method: `skill.kb/must-read.kb/when/choosing-which-claims-to-rule-on-next.md`.

## What this is not

A bare `claims.kb/` beside `questions.kb/` is `Skill(llm-discourse-graph)`, not a ledger; otherwise: `skill.kb/must-read.kb/when/a-claims-directory-may-be-a-discourse-graph.md`.

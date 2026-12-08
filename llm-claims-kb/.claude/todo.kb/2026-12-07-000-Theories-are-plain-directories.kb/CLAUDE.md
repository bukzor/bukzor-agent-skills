# Sub-agent handoffs for moving ledgers to plain theory directories

Each file here is one sub-agent's unit of work toward the parent plan,
`../2026-12-07-000-Theories-are-plain-directories.md`. It carries both
directions of the handoff: the coordinator's brief, then the agent's own
record and report. A handoff file holds only what has no other home.

The rule being applied is `../../../SKILL.md`, "Layout" (the repo's
`llm-claims-kb/SKILL.md`). First run `Skill(llm-claims-kb)`; its "Renames"
section governs every move here.

## Protocol

1. The coordinator writes the file before launch. The launch prompt is only
   "do the task in PATH".
2. The agent keeps its own sections current: **Steps** as checkboxes (`[~]`
   on starting, `[x]` on finishing), **Decisions** with reasons, **Open
   Questions**, and at the end a **Final report**: check results, deviations
   from the brief, anything left unswept. Then it sets `status: done`,
   commits its unit, and replies with the path only.
3. Once done, the file is frozen.

## The target form

For a skill or directory `S` whose ledger is `S/claims.kb/design.claims.kb/`:

| before | after |
|---|---|
| `claims.kb/design.claims.md` | `claims.kb/design.md` |
| `claims.kb/design.claims.kb/` | `claims.kb/design/` |
| `claims.kb/design.claims.jsonschema.yaml` | gone; `S/claims.jsonschema.yaml` beside `claims.kb/` governs, one line: `$ref: "skill://llm-claims-kb/jsonschema/claim.jsonschema.yaml"` (keep its `# yaml-language-server` comment line, as in `llm-design-kb/skeleton/docs/dev/claims.jsonschema.yaml`) |
| a theory `T.md` + `T.kb/` + `T.jsonschema.yaml`, at any depth | `T.md` + `T/`; the stub is deleted |
| a `jsonschema/` directory inside the ledger holding only a copy or `$ref` of the claim schema | deleted, once nothing refers to it |

A ledger already named `claims.kb/design.kb/` (no `.claims`) moves the same
way. The worked example is `llm-design-kb/skeleton/docs/dev/`, converted in
commit edc8b3f.

Keep the `.kb` suffix, and the schema file beside it, exactly where the
schema is not the plain claim schema: a `policy.jsonschema.yaml` reference,
or a schema with fields of its own. Read each `*.jsonschema.yaml` before
deleting it, and list the ones you kept in your report.

Decisions already made:

- Do not write a root `claims.md`. The tools report the root as an open
  theory, and that is accepted for now.
- A `T.kb/` with no `T.md` was an open theory. Give it a `T.md`: `label:`
  the label the tools showed for it before the move, `standing: open`, an
  H1, and one sentence saying it is not yet defined. List these in your
  report.
- Two ledgers under one `claims.kb/` now share one namespace. If
  `llm-claims-kb-flatten` warns of labels it cannot tell apart, report them
  and do not rename a label.
- Files that are not claims (`*.py`, a `CLAUDE.md`) move with their
  directory. Fix whatever imports or names them.
- Historical records keep old paths: `docs/dev/devlog/`, `docs/dev/adr/`,
  a todo with `status: done`. Everything else that names an old path is
  swept, including `why:` lines in other ledgers, skill bodies, bank
  entries, tests and Python.

## Every agent, every task

- Stay inside the brief's scope. Another agent may be running on other
  ledgers. A file outside your ledger that cites it is in your scope for
  those references only: change them with a targeted edit, and never
  rewrite or move that file.
- Use `git mv` for every rename. Never `git stash`: the tree is shared.
- Scratch goes in the repo root's `trash/migrate/UNIT/`.
- Before moving anything, record the baseline there:
  `(cd llm-claims-kb && uv run llm-claims-kb-flatten ../LEDGER)` for each
  old ledger root, stdout and stderr; and the output of
  `llm-kb/bin/llm.kb-validate-links ABSOLUTE_PATH_OF_S`.
- Checks at the end, all in the foreground:
  - the flattened claims are the same set as the baseline, with the same
    labels, sigils and arrows (the new output has one more level of
    indentation and a root line; nothing else may differ);
  - `llm.kb-validate .` at the repo root reports 0 errors;
  - `llm.kb-validate-links` reports no broken link that the baseline did
    not have;
  - `(cd llm-claims-kb && uv run pytest -q)` passes;
  - `bin/llm-claims-kb-graph` on the new root reports no dangling `why:`
    that the baseline did not have;
  - a repo-wide `grep` for each old path fragment finds only historical
    records. Paste the leftover lines into your report.
- Commit with paths named, old and new directories both, never a glob:
  `git commit-files PATH... -- -m MSG`, the message ending with the
  `Co-Authored-By:` trailer your instructions give. Do not push.
- The brief's frontmatter and Problem Statement are the coordinator's; edit
  only your own sections, in place, at most 60 lines.

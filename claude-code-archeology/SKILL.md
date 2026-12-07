---
name: claude-code-archeology
description: "Agent MUST load on /claude-code-archeology, when a question is about what happened in a past Claude Code session (what was tried, decided, or lost), when asked what Claude Code work cost (tokens, dollars), when recovering sessions after a crash or freeze, or before parsing anything under ~/.claude/projects."
---

# Claude Code archeology

> **IMPERATIVE:**
>
> Your FIRST action when this skill loads MUST be:
> `Bash("ls -RF skill.kb/must-read.kb/")`
>
> That listing is an index of triggers: each filename names the occasion to
> read it. Walk it while planning, before ANY action, and read every entry
> whose trigger matches the work at hand — `before/` entries must be read
> *before* the action they name, not alongside it.

`~/.claude/projects/*/*.jsonl` is the only durable record of most work
done here. It answers questions nothing else can -- what was tried and
abandoned, what a command printed before the machine froze, what was
decided in a conversation that ended without a commit. Treat it as a
primary source.

Never `grep` the raw JSONL. It matches JSON-escaped text, misses
anything split across content blocks, and prints a 4000-column line on a
hit. Use the tools below; they decode first.

## The tools

| command                                     | answers                                                     |
| ------------------------------------------- | ----------------------------------------------------------- |
| `claude-search PATTERN [--role talk] [--all]` | which session discussed this, with snippets                  |
| `claude-inventory [--days N] [--sh]`          | what was I working on; `--sh` emits resume commands          |
| `claude-branch-list FILE [--branches-only]`   | the file's tree, marking real rewind points                  |
| `claude-branch-extract [--as-session CWD]`    | linearize one branch into a new resumable JSONL              |
| `claude-jsonl-cwd FILE`                       | the directory a session ran in (needed to resume it)         |
| `claude-jsonl-path DIR`                       | the projects/ dir holding a cwd's sessions                   |
| `claude-jsonl-display < FILE`                 | render a transcript readably -- **on stderr**; stdout carries only a machine-oriented `result.result` line, if any, so `\| tail`/`\| grep` on stdout alone will not see it |
| `claude-jsonl-to-log < FILE`                   | same rendering, captured to a `.log` file beside it           |

Library behind them: `claude_code_archeology.{session,search,inventory,
tree,format_short,branch_extract}` -- import it rather than re-parsing
when a question needs custom analysis:

```sh
uv run --project ~/repo/github.com/bukzor/bukzor-tools python - <<'PY'
from claude_code_archeology import session
PY
```

Every module is doctested; `uv run pytest` in that repo runs them.

The `claude-tokens*` tools answer what a session or task cost.

## Format facts that bite

- **The file is a forest, not a log.** Records carry `uuid` and
  `parentUuid`; a rewind writes new records as *siblings* of the old
  continuation, and each compaction starts a new root. `--resume` and the
  rewind picker walk back from the newest record only, so abandoned
  branches and every pre-compaction era are unreachable in the UI --
  extraction is the only way back -- but fully present in the file.
  That's where "we tried that and it didn't work" lives.
- **A compaction root's parent is in a second field.** Its
  `compact_boundary` record has a null `parentUuid` and names the era it
  summarised in **`logicalParentUuid`**. Walk `parentUuid` alone and every
  pre-compaction era reads as abandoned -- which is right for the rewind
  picker and wrong for anything measuring what was thrown away. All 294
  boundaries here carry the field; missing it overstated abandoned-branch
  spend sevenfold, reporting 7.3% as 54%
  (`~/.claude/docs/dev/claims.kb/`, COMPACT_PARENT).
- **The `projects/<slug>/` name is not invertible.** The slug maps both
  `/` and `.` to `-`, so `prototype.chatfs/docs` and
  `prototype-chatfs-docs` collide. Read `cwd` from the records
  (`claude-jsonl-cwd`); never decode the directory name. Last value
  wins, since resuming from elsewhere rewrites it.
- **`type: user` is not "the user typed this".** Tool results are stored
  as user records. Distinguishing them (`role_of`, `is_user_text`) is
  what makes "what did I actually ask for" answerable.
- **Subagent transcripts live under the parent session**, in
  `projects/<slug>/<session-id>/subagents/agent-<id>.jsonl`, with every
  record marked `isSidechain: true`. Nothing globbing `projects/*/*.jsonl`
  sees them -- not `--resume`, not the tools above unless pointed at the
  file. They are shaped like sessions otherwise, so
  `claude-branch-extract --as-session CWD` re-homes one as a session of
  its own: the marks come off, `cwd` moves to the directory the work
  belongs in, and it resumes like anything else. What does not come
  back is the agent definition it ran under -- the promoted session
  gets the plain system prompt and the session's own model.
- **User-role text is often harness-injected**: compaction summaries,
  skill preambles, command wrappers, `[Request interrupted...]`. Filter
  it before drawing conclusions about what a person said.
- Files are append-only, so a frozen or killed session loses nothing but
  the in-flight turn. A crashed write can leave one malformed line;
  parse defensively rather than failing the whole file.

## Rewinding to a state the picker will not offer

An abandoned branch can be extracted and resumed.

## Recovery after a crash or freeze

`bin/dead-sessions` (beside this file; stdlib only, read-only) lists what
the crash killed. `~/.claude/sessions/<pid>.json` is the live-session
registry: an entry outlives a crash, and pid plus `procStart` tell a dead
session from a reused pid. For each dead session it prints the cwd, the
resume command, the last prompt and reply, tool calls that never got a
result, and sub-agents whose `meta.json` lacks `finished`.
`claude-inventory --days 2 --sh` casts a wider net: every recent session,
registered or not.

## Mining a session for evidence

Two habits keep this honest:

- Quote what the record says, and cite `file:line` (the tools print line
  numbers for exactly this). A transcript is a record of what was
  *claimed* at the time, which is not the same as what was true.
- A session's own summary of itself -- compaction summaries, `ai-title`
  records -- is a lossy secondary source. Check it against the records
  it summarizes before repeating it.

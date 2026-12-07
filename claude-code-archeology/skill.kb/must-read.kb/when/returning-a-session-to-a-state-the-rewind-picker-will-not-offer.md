# When returning a session to a state the rewind picker will not offer

An abandoned branch can be extracted and resumed.

Extraction hands you a whole branch and `/rewind` cuts it back, and
between them that is the whole recipe:

1. `claude-branch-list FILE` (or a `claude-search` hit) names any record
   on the branch you want -- a locator, not a boundary.
2. `claude-branch-extract FILE <uuid>` writes a new session holding that
   branch through its tip; add `--as-session <cwd>` when the source is a
   subagent's.
3. `cd <cwd> && claude --resume <new-id>`, `/rewind` to the prompt of
   yours the state sits behind, then send the turn again.

**Extraction running forward to the tip is wanted, not a gap.** Naming
the record and stopping there is `/rewind`'s job, done later and better:
the picker offers every prompt of yours, and taking one drops the later
era from context. An extraction-time cut was tried and removed for
duplicating it. The residue -- dropping a tail mid-turn, where no prompt
of yours precedes the cut -- is `claude-jsonl-truncate`'s job, in place
or to a fresh id (`Skill(claude-code-surgery)`), not a second flag
here. Do not re-add one.

Two things do not come back with it: the repo state the dropped turn
worked against -- version control is the only rewind for that, so commit
each step of anything you may want to re-run -- and, for a promoted
subagent, its agent definition. Re-asking without rewinding is not the
same experiment: the first answer stays in context, and what comes back
is a revision of it.

**A subagent is not rewound by rewinding its caller.** Its transcript is
a separate append-only file, bound to the spawning tool-use by
`subagents/agent-<id>.meta.json` and resumed through its `agentId`, and
the file-history records backing `/rewind` cover the repo only, never
`~/.claude/projects`. So a caller cut plus a re-sent turn reaches a
subagent that remembers everything. Cut both files, or -- better for
anything you may want to replay -- run the other side as its own session
and drive it with `SendMessage`.

In-place surgery -- cutting a poisoned tail so the *same* agent id
resumes, clearing a `stoppedByUser` refusal in the meta.json -- is
`Skill(claude-code-surgery)`.

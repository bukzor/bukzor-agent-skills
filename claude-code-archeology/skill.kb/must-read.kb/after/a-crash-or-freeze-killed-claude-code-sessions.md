# After a crash or freeze killed Claude Code sessions

The dead sessions are known (`bin/dead-sessions`); these steps sort and revive them.

1. Sort the sessions into three kinds:
   - *interrupted*: `busy`, a tool call with no result, or an unfinished
     sub-agent;
   - *idle with uncommitted work*: its last reply says so;
   - *clean*.

   Run `git status` and `git log` in each cwd: a dead sub-agent may have
   left partial edits, or none.
2. Resume the interrupted ones in new tmux windows, sending no prompt:
   `tmux new-window -d -n NAME -c CWD`, then
   `tmux send-keys -t NAME 'claude --resume ID' Enter`. Check that each one
   came up with `tmux capture-pane -p -t NAME`. Never send a message to a
   resumed session: a coordinator may relaunch sub-agents that have side
   effects. Give the user a suggested message instead, saying what died,
   when, and the state of the tree.
3. A dead sub-agent's result never reaches its parent, so the parent has to
   relaunch it. The CLI says so on resume ("didn't finish before the
   previous session ended").
4. The crash time is the newest write across the transcripts and
   `~/.claude/backups/`, not the boot time (`/proc/uptime`).
5. When a session's useful work is on an abandoned branch,
   `claude-branch-list` it and extract the branch rather than hunting
   through the live chain.

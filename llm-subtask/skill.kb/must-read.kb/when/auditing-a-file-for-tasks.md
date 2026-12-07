# When auditing a file for tasks

Read when reviewing a file for tasks, or to see where the inventory scans.

This applies in every location the inventory scans:

- `*/.claude/todo.md`
- `*/.claude/sessions.kb/*.md`
- `CLAUDE.*Task*.md`
- (`todo.kb/` and `todo.d/` use "existence is signal" — files there
  count regardless of bullets — but their **inline** items still need
  brackets to be enumerated.)

**Audit:** when reviewing a file for tasks, search for `^ *- [^[]` —
those are non-task bullets (no brackets at all). Convert to a bracketed
status if they're work; rewrite as prose if they're not.

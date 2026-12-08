---
label: MOVE_CUT
standing: agent
why:
  - a-move-is-tried-and-what-breaks-is-named.md
---

# A cut makes one kind two

A kind that does two jobs is split into one kind per job. Often each half
then folds into a kind that already exists. A cut removes the rules that
said which job was meant when. Its cost is the new seam between the
halves, and more parts.

Example, bukzor-tea at `a4e53a3`: the pump was cut along purity into a run and `Changes`, two
pure mealy machines, and the pump, which keeps only the queue, re-entry,
failure and performing. The rules about what the pump may do purely went
into the machines (`python/.claude/rationalize.kb/2026-12-07-043-the-pump-cut-along-purity.md`).

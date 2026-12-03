# Before Showing Revisions to a Ledger

`SKILL.md`'s core states the rule -- every render is a patch. Two
consequences for the writer:

- Silence endorses the last version. If a claim no longer holds, say
  so -- revise it or strike it; omitting it does not retract it.
- A partial render never means "the ledger is now only these." Where
  the full state matters -- at flush, or on `claim list` -- render it
  all.

A ledger in a file is revised by editing it, and the diff is the patch:
a claim left in the file is endorsed as it stands.

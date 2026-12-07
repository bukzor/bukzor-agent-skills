# When the user gives a claim command

A `claim *` marker command names one operation on the ledger.

- `claim list` -- render the surviving ledger
- `claim add XY: TEXT` -- add a claim; the colon survives here alone,
  because what follows it *is* the claim line
- `claim accept XY` -- the user's ruling; re-sign `XY!`, with a clause of
  grounds (`XY?!` where evidence is still owed: `../before/signing-a-claim.md`)
- `claim contest XY` -- reopen; mark `XY?`
- `claim retract XY` -- retract and propagate: `../after/retracting-a-claim.md`
- `claim certify XY` -- name an executable check, run it; on success the
  claim goes bare, suffixed `-- certified(CHECK)`
- `claim flush` -- end-of-context extraction:
  `the-context-or-session-is-ending.md`

---
label: GROUND
standing: open
holder: agent
why:
  - every-claim-has-one-court.md
  - an-arrow-takes-its-force-from-its-target.md
---

# A claim stands on the closing events beneath it

> [!DRAFT] 2026-12-04, 29047d18; vetoable

A claim's ground is the set of acts and checks reachable beneath it
through the claims it cites. A derived claim is in force only while
every event in its ground is. Withdrawing one takes out of force every
derived claim above it, and nothing else.

Smallest example, from the ledger this was read off: `MACHINE_CONF`
cites `CHECK_BY_REPLAY`, a choice. Withdraw the choice and
`MACHINE_CONF` falls; the claims beside it that cite other things do
not.

What would close this: a claim found in force after an event in its
ground was withdrawn, in any ledger, refutes it.

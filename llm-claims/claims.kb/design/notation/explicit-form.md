---
label: EXPLICIT_FORM
standing: open
why:
  - ../structure.md
  - ../ownership.md
non-claim-tokens:
  - DRAFT
  - CLAIM3
  - KEYBOARD_PROBLEM
  - CHECK_BY_REPLAY
  - SHADERS
  - MACHINE_CONF
  - REPLAY_TRACE
  - PURE_STEP
  - KERNEL_ORACLE
  - FORMAL_PROOF
  - LIVENESS
  - BASIS_FIT
ontology:
  - explicit form
  - abbreviation
stale-when: a coordinate of the structure that the fields cannot state, or a field that states none
---

# explicit-form -- a notation that writes each coordinate out

> [!DRAFT] 2026-12-04, 29047d18; vetoable

> [!@bukzor] 2026-12-04, 29047d18
> as a concrete exercise, let's consider a separte notation that's more
> concerned with exactness than ergonomics.
> proposal: keep the markdown bullets, replace the sigils with something
> more explicit, like:
>
> * CLAIM3{court:user state:pending accepted:bob,alice}: prose that defines "CLAIM3"
>
> [...] it's a two-party system with subjects "user" and "agent", but the
> "zere, one many" design rule suggests that this should be extended to
> an unbounded number of parties. Naming the party fixes that nit.

The explicit form keeps one claim per bullet and writes each
coordinate as a field after the label. The owner proposed it as an
exercise; the three amendments below are the agent's, and nobody has
ruled on either.

- **The court names what closes the claim:** a party's name, `check`,
  or `premises`. A role such as "user" is replaced by the party.
- **The closing event is stored, and pending is its absence.** For a
  party's court it names who acted; for a check, the procedure and the
  version of the world (`EXPIRY`). For `court:premises` nothing is
  stored: whether it is closed is computed (`GROUND`).
- **`adopted:` lists the parties with a working answer.** The owner's
  word was `accepted:`; "accept" already names the ruling that closes
  a claim, and that confusion once put the owner's name on `BASIS_FIT`.

```
* KEYBOARD_PROBLEM{court:bukzor closed:bukzor@2026-12-03}: ...
* CHECK_BY_REPLAY{court:bukzor closed:claude@2026-12-03}: ...
* SHADERS{court:bukzor adopted:claude}: ...
* MACHINE_CONF{court:premises} <- CHECK_BY_REPLAY REPLAY_TRACE PURE_STEP: ...
* KERNEL_ORACLE{court:check closed:"lake test"@558641b}: ...
* FORMAL_PROOF{court:check adopted:claude,bukzor}: ...
* LIVENESS{court:check}: ...
```

`CHECK_BY_REPLAY` shows delegation with no field for it: the court is
one party and the closer another (`JURISDICTION`).

Not yet sayable: a court of several parties (`JOINT_COURT`); a
withdrawal, which is a second event and must not overwrite the first;
and a pending check with no procedure named.

What would close this: the owner's ruling, after one real ledger has
been carried in this form.

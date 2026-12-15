---
label: TENSE
standing: user
why:
  - ../requirements.kb/tense-known.md
  - tense.kb/frozen-when-done.md
authority:
  address: "97605ccb"
  words: "agreed: update the subagent-handoffs skill with this proposal"
  about: open and done handoff files
---

# What a handoff file's text claims

A handoff file's `status:` is its tense: an open handoff file states
the current truth, and a done handoff file is a frozen record of what
its agent did.

- Open: an amendment is an in-place edit, and a mistake is deleted,
  not documented.
  - An edit only adds to what a running agent has read. To withdraw
    something it has read (a leak, a bias, a wrong premise), stop the
    agent, edit the file, and start a fresh agent on the edited file.
- Done: nobody updates it. A later correction is a new unit, or an
  edit to the fact's home.

> [!@bukzor] 2026-12-13, 25182370, sensatim: the open-file bullet
> above needs a case for context an edit cannot take back: "amend
> handoff protocol to handle un-amendable context problems". The
> stop-edit-restart wording is the agent's.

The answers weighed are in `tense.kb/`.

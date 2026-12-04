---
label: SHORTHAND
standing: open
why:
  - ../explicit-form.md
  - ../../structure.kb/where-is-the-court-of-a-pending-claim-recorded.md
---

# Defaults and abbreviations recover the short form

> [!DRAFT] 2026-12-04, 29047d18; vetoable

> [!@bukzor] 2026-12-04, 29047d18
> with some well-chosen defaults and shorthands we can regain 70-90% of
> the old ergnomics, i think

Each short mark is an abbreviation with one exact expansion into the
explicit form (`EXPLICIT_FORM`), and the long form is written only
where the two-party default does not fit. The scheme below is the
agent's; whether the shipped marks are redefined this way is pending
with the owner
(`../../../../.claude/todo.kb/2026-12-04-000-Redefine-the-sigils-as-abbreviations-of-the-explicit-form.md`).

A header names the two parties most lines mean, `owner:` and
`writer:`, and says that who and when come from the commit unless a
line says otherwise.

| Written | Expands to |
|---|---|
| no marker, with arrows | `{court:premises}` |
| `X!` | `{court:owner closed:owner}` |
| `X+` | `{court:owner closed:writer}` |
| `X?{bukzor}` | `{court:bukzor}` |
| `X?+{check}` | `{court:check adopted:writer}` |
| `X?!{check}` | `{court:check adopted:owner}` |
| `X!{alice}` | `{court:alice closed:alice}` |
| `X+{alice}` | `{court:alice closed:writer}` |

Two things take no default:

- The court of a pending claim. A bare `X?` would have to guess
  between evidence and a ruling, and a wrong guess files the claim in
  the wrong queue with nothing to show it (`PENDING_COURT`).
- A line with no marker and no arrows. It is a claim pending in a
  check and showing no sign of it, so it is a finding.

What would close this: the owner's ruling on the redefinition.

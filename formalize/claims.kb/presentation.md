---
label: PRESENTATION
standing: agent
why:
  - design/purpose/find-the-minimal-basis.md
  - design/run/unify-at-equal-cost.md
  - design/run/look-for-a-simpler-formalism.md
ontology:
  - presentation
  - kind
  - rule
  - cross-cutting
  - move
  - eliminated
  - localized
  - seam
non-claim-tokens:
  - CLAUDE
  - DRAFT
  - TODO
  - TEA
stale-when: a rule that names several kinds is removed by a move no claim here names
---

# presentation -- how a rule is removed without changing what a design means

A design is presented as kinds of thing and the rules that relate them. A
change of presentation keeps what the design means, and changes which
kinds and rules are written down. This ledger holds its vocabulary:

- the moves that change a presentation;
- what removing a rule means: eliminated, or only localized;
- what a rule that no move removes tells you, its seam.

It is what `/formalize`'s Reduce step and its pressures toward unifying
and toward a simpler formalism do, named one move at a time.

> [!@bukzor] 2026-12-08, session `python-reader`, sensatim: "please find a
> good home for a claim-kb of 'change of presentation'"; then, of
> `/formalize`'s ledger: "please do. it may be better organization to keep
> a separate ledger-theory".

> [!DRAFT] agent-authored 2026-12-08, `python-reader`, vetoable: every
> claim and every word of this ledger. It was drawn from one design,
> bukzor-tea's TEA library: a sandbox repository, `bukzor-sandbox/bukzor-tea`.
> Its examples are cited there by file and commit, and a second design
> would test them.

## Claims

```
PRESENTATION_CHANGE ──► ELIMINATE_OR_LOCALIZE ──► SEAM
        │
        └──► TRY_THE_MOVE ──► MOVE_FOLD, MOVE_CUT, MOVE_LIFT, MOVE_GENERALIZE,
                              MOVE_RESTRICT, MOVE_REPRESENT, MOVE_DEFER
```

| File | Label |
|---|---|
| `presentation/a-change-of-presentation-keeps-the-meaning.md` | PRESENTATION_CHANGE |
| `presentation/a-cross-cutting-rule-is-eliminated-or-localized.md` | ELIMINATE_OR_LOCALIZE |
| `presentation/a-move-is-tried-and-what-breaks-is-named.md` | TRY_THE_MOVE |
| `presentation/a-rule-no-move-removes-names-its-seam.md` | SEAM |
| `presentation/a-fold-makes-two-kinds-one.md` | MOVE_FOLD |
| `presentation/a-cut-makes-one-kind-two.md` | MOVE_CUT |
| `presentation/a-lift-moves-a-rule-to-another-layer.md` | MOVE_LIFT |
| `presentation/generalizing-makes-a-special-case-an-instance.md` | MOVE_GENERALIZE |
| `presentation/restricting-a-kind-leaves-a-rule-nothing-to-say.md` | MOVE_RESTRICT |
| `presentation/re-representing-makes-a-rule-hold-by-construction.md` | MOVE_REPRESENT |
| `presentation/deferring-drops-the-capability-that-needs-the-rule.md` | MOVE_DEFER |

## Scans

```bash
grep -rH '^standing:' presentation/   # who signed what
llm-claims-kb-flatten presentation    # the theory, as one text (from formalize/claims.kb)
```

# Graph Health

> [!DRAFT] agent-authored 2026-12-03, vetoable: the four findings are the
> ones a drawing of a ledger's files shows; the repair for each is new.

The arrows are the ledger's support, so a ledger is as sound as they are
wired. Read every `<-` against the labels the ledger defines.

- **Dangling.** An arrow naming no label in the ledger supports nothing.
  Point it at the claim it meant, or drop it.
- **Ring.** A cycle of arrows is mutual support, which is no support at
  all. Every claim on it stays unsupported until something outside the
  ring lands; find that, or state the choice the ring was hiding
  (`stated-choices.md`).
- **Dust.** A ledger whose claims fall into many unconnected pieces,
  rather than one, has its arrows in prose instead of in `<-` -- the
  failure this notation exists to prevent. Move them into the arrows.
- **Redundant.** An arrow that a path through other arrows already
  implies cites something inherited. Whether that directness was meant
  is a question for the claim; drop the arrow if it was not.

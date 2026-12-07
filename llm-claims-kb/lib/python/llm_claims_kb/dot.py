"""Emit graphviz DOT for a claim ledger kept as files.

Two graphs of the same ledger: `--level theory` draws the theory poset
from the defining claims' `why:`; `--level claim` draws every claim,
clustered by theory, with its `why:` arrows. Arrows point the
way support flows -- from the prior claim to the one that rests on it
-- so the drawing reads in the same direction as the ledger's own
`<name>.claims.md` spine.

A `why:` target that names no file at all is drawn red and reported on
stderr; that is the one lint this tool owes its reader. One that names a file
in another ledger is drawn gray instead -- the citation resolves, and only its
standing is beyond what this drawing was pointed at.
"""

import argparse
import sys
import textwrap
from pathlib import Path
from typing import cast

from .ledger import (
    Claim,
    Ledger,
    Theory,
    dangling,
    foreign,
    imported,
    mark_of,
    read_ledger,
)

# The ink each standing earns. `bare` needs no judge, so it gets the
# default ink; the rest name a judge.
COLOR = {"bare": "gray20", "open": "gray55", "agent": "#1f78b4", "user": "#33a02c"}


def escape(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def node_label(claim: Claim) -> str:
    """The ledger label over the file name read back as the sentence it is."""
    said = escape(f'"{claim.stem.replace("-", " ")}"')
    lines = "<BR/>".join(textwrap.wrap(said, 26))
    return f"<<B>{escape(claim.cited_as)}</B><BR/><I>{lines}</I>>"


def foreign_node(identity: str, claim: Claim | None) -> str:
    """A cited claim from another ledger, drawn like any other and clickable
    through to it -- gray and dashed because this drawing was not pointed at
    the ledger that holds it, so its neighbours are off the page. A citation
    naming no claim has no label to draw, and keeps its path."""
    if claim is None:
        return f'  "{identity}" [label="{identity}", color=gray55, style=dashed];'
    else:
        return (
            f'  "{identity}" [label={node_label(claim)}, color=gray55,'
            f' style=dashed, URL="{claim.url}", tooltip="{node_tooltip(claim)}"];'
        )


def theory_node(theory: Theory) -> str:
    """A theory as its defining claim: the label wears the sigil that claim signed."""
    said = theory.cited_as
    return (
        f'  "{theory.name}" [label="{said}\\n{theory.stem}.kb\\n{len(theory.claims)} claims"'
        f', color="{COLOR[theory.standing]}"];'
    )


def dot_theories(ledger: Ledger, rankdir: str) -> str:
    names = {theory.name for theory in ledger.theories}
    lines = [
        f'digraph "{ledger.name}" {{',
        f"  rankdir={rankdir};",
        '  node [shape=box, style=rounded, fontname="Helvetica"];',
    ]
    lines += [theory_node(theory) for theory in ledger.theories]
    lines += [
        f'  "{prior.id}" -> "{theory.name}";'
        for theory in ledger.theories
        for prior in theory.priors
    ]
    # Containment is support too -- the words come down the tree -- but it is
    # read off the paths rather than declared, so it is drawn as the weaker line.
    lines += [
        f'  "{theory.container}" -> "{theory.name}" [style=dashed, arrowhead=empty];'
        for theory in ledger.theories
        if theory.container in names
    ]
    return "\n".join(lines + ["}"])


def node_tooltip(claim: Claim) -> str:
    """The claim's own words, wrapped -- an SVG `title`, so hovering reads it."""
    lines = (
        line.replace("\\", "\\\\").replace('"', '\\"')
        for line in textwrap.wrap(claim.gist, 64)
    )
    return "\\n".join(lines)


def dot_legend() -> list[str]:
    """A key to the sigils and their ink, as the graph's own label: a legend
    that is a node competes with the claims for a rank and a column."""
    gloss = {
        ("bare", None): "stands on its premises",
        ("open", None): "open, no answer held",
        ("open", "agent"): "open, the agent's answer held",
        ("open", "user"): "open, the user's answer held",
        ("agent", None): "the agent's stipulation",
        ("user", None): "the user's stipulation",
    }
    cells = "".join(
        f'<TD BORDER="1" COLOR="{COLOR[standing]}"><B>LABEL{mark_of(standing, holder)}</B><BR/><I>{why}</I></TD>'
        for (standing, holder), why in gloss.items()
    )
    # A verdict has no sigil of its own -- it strikes the label the judge
    # signed -- so the key shows the shape rather than a mark to memorize.
    cells += (
        f'<TD BORDER="1" COLOR="{COLOR["user"]}"><B>~~LABEL!~~</B><BR/>'
        "<I>ruled against</I></TD>"
    )
    table = "".join(
        [
            '<TABLE BORDER="0" CELLSPACING="6" CELLPADDING="4">',
            '<TR><TD ALIGN="LEFT"><B>legend</B><BR/><I>standing</I></TD>',
            cells,
            "</TR></TABLE>",
        ]
    )
    return [f'  labelloc="t"; labeljust="l"; label=<{table}>;']


def dot_claims(ledger: Ledger, rankdir: str) -> str:
    lines = [
        f'digraph "{ledger.name}" {{',
        f"  rankdir={rankdir};",
        "  newrank=true;",
        '  node [shape=box, style=rounded, fontname="Helvetica", fontsize=10];',
        '  graph [fontname="Helvetica", labeljust=l];',
    ]
    lines += dot_legend()  # first, so it lands leftmost on the rank it pins to
    for theory in ledger.theories:
        # The defining claim is drawn inside the cluster it names: it is a
        # claim, and the reader who wants the ontology wants it in place.
        lines.append(f'  subgraph "cluster_{theory.name}" {{')
        lines.append(f'    label="{theory.path.name}"; color=gray75; style=rounded;')
        lines += [
            f'    "{claim.id}" [label={node_label(claim)}, color="{COLOR[claim.standing]}", URL="{claim.url}", tooltip="{node_tooltip(claim)}"];'
            for claim in (*filter(None, [theory.defining]), *theory.claims)
        ]
        lines.append("  }")
    lines += [
        f'  "{missing}" [label="{missing}\\n(missing)", color=red, style=dashed];'
        for missing in dangling(ledger)
    ]
    outside = imported(ledger)
    lines += [
        foreign_node(other, outside.get(other)) for other in foreign(ledger)
    ]
    scopes = {claim.id: claim.scope for claim in ledger.claims}
    # Within a theory the arrows are the argument; across theories they
    # are the tower's shape -- drawn thinner. The distinction rides on
    # penwidth, not color, because `edgepaint` owns color downstream.
    lines += [
        (
            f'  "{prior.id}" -> "{claim.id}";'
            if claim.scope and scopes.get(prior.id) == claim.scope
            else f'  "{prior.id}" -> "{claim.id}" [penwidth=0.5];'
        )
        for claim in ledger.claims
        for prior in claim.why
    ]
    return "\n".join(lines + ["}"])


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    _ = parser.add_argument("ledger", type=Path, help="a `*.claims.kb/` directory")
    _ = parser.add_argument("--level", choices=("claim", "theory"), default="claim")
    _ = parser.add_argument(
        "--rankdir",
        choices=("LR", "TB"),
        help="flow direction; default TB for claims, LR for theories",
    )
    args = parser.parse_args()
    root = cast(Path, args.ledger)
    level = cast(str, args.level)
    rankdir = cast(str | None, args.rankdir)

    ledger = read_ledger(root)
    for missing in dangling(ledger):
        print(f"{root}: dangling why: reference: {missing}", file=sys.stderr)
    for other in foreign(ledger):
        print(f"{root}: why: reference into another ledger: {other}", file=sys.stderr)
    if level == "claim":
        print(dot_claims(ledger, rankdir or "TB"))
    elif level == "theory":
        print(dot_theories(ledger, rankdir or "LR"))
    else:
        raise AssertionError(level)


if __name__ == "__main__":
    main()

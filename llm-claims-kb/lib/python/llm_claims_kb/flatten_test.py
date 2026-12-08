import re
from pathlib import Path

from .flatten import flatten
from .grounding_test import write_claim
from .ledger import read_ledger, standing_of

# What a flattened line says of one claim: its label and the mark it wears,
# as a line opens (`* LABEL?+ <- ...`) and as an arrow cites it.
SAID = re.compile(r"(?<![A-Z0-9_])([A-Z][A-Z0-9_]+)([?+!]*)")


class DescribeHeldOpenClaims:
    """`standing: open` plus `holder:` is an open question with a held answer:
    the chat form writes it `?+` or `?!`, and reads it back the same."""

    def ledger(self, tmp_path: Path) -> Path:
        kb = tmp_path / "x.claims.kb"
        (tmp_path / "x.claims.md").write_text(
            "---\nlabel: ROOT\nstanding: user\nontology: [x]\n---\n\n# Root\n\nRoot.\n"
        )
        write_claim(kb / "q.md", "QQ", "open")
        write_claim(kb / "a.md", "AH", "open", extra="holder: agent\n")
        write_claim(kb / "u.md", "UH", "open", extra="holder: user\n")
        write_claim(kb / "d.md", "DD", "bare", why=("q.md", "a.md", "u.md"))
        return kb

    def it_round_trips_each_mark_through_the_flattened_text(self, tmp_path: Path):
        ledger = read_ledger(self.ledger(tmp_path))
        text = flatten(ledger, tmp_path)
        opened = {
            match[1]: standing_of(match[2])
            for line in text.splitlines()
            if (match := re.match(r"\s*\* " + SAID.pattern, line))
        }

        assert opened == {
            claim.label: (claim.standing, claim.holder) for claim in ledger.claims
        }
        assert opened["AH"] == ("open", "agent")
        assert opened["UH"] == ("open", "user")
        assert opened["QQ"] == ("open", None)

    def it_cites_a_held_claim_wearing_its_holder(self, tmp_path: Path):
        text = flatten(read_ledger(self.ledger(tmp_path)), tmp_path)

        assert "DD <- QQ? AH?+ UH?!:" in text


class DescribeProseCites:
    """A claim body cites a claim file by path; the paste has no files, so the
    cite reads back as the label, whether the theory's directory is plain or
    carries the older `.kb` suffix."""

    def it_reads_a_cite_through_a_plain_theory_directory_as_a_label(
        self, tmp_path: Path
    ):
        kb = tmp_path / "x.claims.kb"
        (tmp_path / "x.claims.md").write_text(
            "---\nlabel: ROOT\nstanding: user\nontology: [x]\n---\n\n# Root\n\nRoot.\n"
        )
        write_claim(kb / "t.md", "TT", "bare")
        write_claim(kb / "t" / "a.md", "AA", "bare")
        (kb / "u.md").write_text(
            "---\nlabel: UU\nstanding: bare\n---\n\n# UU\n\nSee `t/a.md`.\n"
        )

        text = flatten(read_ledger(kb), tmp_path)

        assert "See `AA`." in text

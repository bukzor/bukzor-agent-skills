import pytest

from .ownership import hyphenated, says, spoken, words

SPELLINGS = ("edge-input", "edge_input", "edgeInput", "EDGE_INPUT")
PLURALS = ("edge-inputs", "edge_inputs", "edgeInputs", "EDGE_INPUTS")


def heard(text: str, word: str) -> frozenset[str]:
    return spoken(hyphenated(text), {hyphenated(word)})


class DescribeCompoundSpelling:
    """One coined word, whichever language's case convention spells it."""

    @pytest.mark.parametrize("spelling", SPELLINGS)
    def it_hyphenates_every_spelling(self, spelling: str):
        assert hyphenated(spelling) == "edge-input"

    @pytest.mark.parametrize("stipulated", SPELLINGS)
    @pytest.mark.parametrize("written", SPELLINGS + PLURALS)
    def it_hears_the_word_in_any_spelling(self, written: str, stipulated: str):
        text = f"the {written} feeds it."
        assert heard(text, stipulated) == {"edge-input"}
        assert says(hyphenated(text), hyphenated(stipulated))

    @pytest.mark.parametrize("written", SPELLINGS + PLURALS)
    def it_hears_no_plain_word_inside_a_compound(self, written: str):
        text = f"the {written} feeds it."
        assert heard(text, "edge") == frozenset()
        assert not says(hyphenated(text), "edge")
        assert heard(text, "input") == frozenset()
        assert not says(hyphenated(text), "input")

    @pytest.mark.parametrize("written", SPELLINGS)
    def it_counts_the_compound_as_one_candidate(self, written: str):
        found = words(hyphenated(f"the {written} feeds it."))
        assert found == ("the", "edge-input", "feeds", "it"), found


class DescribePlainWords:
    def it_hears_a_plain_word_and_its_plural(self):
        assert heard("an edge, and edges.", "edge") == {"edge"}
        assert says(hyphenated("two edges"), "edge")

    def it_hears_a_word_beside_a_double_dash(self):
        text = hyphenated("the edge--and nothing else")
        assert heard(text, "edge") == {"edge"}
        assert says(text, "edge")

import pytest

from days.day01.solution import part1, part2

# Paste the example from the puzzle description between the triple quotes.
EXAMPLE = """
""".strip("\n")


@pytest.mark.parametrize(
    ("data", "want"),
    [
        (EXAMPLE, 0),  # TODO: expected answer from the puzzle text
    ],
)
def test_part1(data, want):
    if not data or not want:
        pytest.skip("TODO: fill in example input and expected answer")
    assert part1(data) == want


@pytest.mark.parametrize(
    ("data", "want"),
    [
        (EXAMPLE, 0),  # TODO: expected answer from the puzzle text
    ],
)
def test_part2(data, want):
    if not data or not want:
        pytest.skip("TODO: fill in example input and expected answer")
    assert part2(data) == want

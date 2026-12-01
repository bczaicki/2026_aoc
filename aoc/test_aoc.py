import pytest

from aoc import DIRS4, DIRS8, Grid, Point, blocks, ints, lines


def test_lines_and_blocks():
    assert lines("a\nb\r\nc") == ["a", "b", "c"]
    assert blocks("a\nb\n\nc") == ["a\nb", "c"]


@pytest.mark.parametrize(
    ("s", "want"),
    [
        ("", []),
        ("1 2 3", [1, 2, 3]),
        ("x=3, y=-12", [3, -12]),
        ("Game 42: 7 red", [42, 7]),
    ],
)
def test_ints(s, want):
    assert ints(s) == want


def test_grid():
    g = Grid("#.\n.S")
    assert (g.width, g.height) == (2, 2)
    s = g.find("S")
    assert s == Point(1, 1)
    assert len(g.neighbors(s, DIRS4)) == 2
    assert len(g.neighbors(s, DIRS8)) == 3
    assert Point(2, 0) not in g
    assert Point(0, -1) not in g
    assert str(g) == "#.\n.S"
    assert s + (1, 0) == Point(2, 1)

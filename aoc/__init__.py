"""Small helpers shared across Advent of Code days."""

from __future__ import annotations

import re
import sys
import time
from collections.abc import Callable, Iterator
from pathlib import Path
from typing import NamedTuple

# ---------------------------------------------------------------------------
# Input


def read_input(path: str | Path) -> str:
    """Read a file and strip trailing newlines."""
    return Path(path).read_text().rstrip("\r\n")


def run(solution_file: str, part1: Callable[[str], object], part2: Callable[[str], object]) -> None:
    """Run both parts against input.txt next to `solution_file` (or argv[1]) and time them."""
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(solution_file).parent / "input.txt"
    data = read_input(path)
    for name, fn in (("Part 1", part1), ("Part 2", part2)):
        start = time.perf_counter()
        answer = fn(data)
        ms = (time.perf_counter() - start) * 1000
        print(f"{name}: {answer}  ({ms:.2f} ms)")


# ---------------------------------------------------------------------------
# Parsing


def lines(s: str) -> list[str]:
    """Split into lines."""
    return s.replace("\r\n", "\n").split("\n")


def blocks(s: str) -> list[str]:
    """Split into groups separated by blank lines."""
    return s.replace("\r\n", "\n").split("\n\n")


_INT_RE = re.compile(r"-?\d+")


def ints(s: str) -> list[int]:
    """Every integer in s, including negatives: "x=3, y=-12" -> [3, -12]."""
    return [int(m) for m in _INT_RE.findall(s)]


# ---------------------------------------------------------------------------
# Grids


class Point(NamedTuple):
    """2D coordinate. x is the column, y is the row (y grows downward)."""

    x: int
    y: int

    def __add__(self, other: tuple[int, int]) -> Point:  # type: ignore[override]
        return Point(self.x + other[0], self.y + other[1])

    def __sub__(self, other: tuple[int, int]) -> Point:
        return Point(self.x - other[0], self.y - other[1])

    def manhattan(self, other: tuple[int, int]) -> int:
        return abs(self.x - other[0]) + abs(self.y - other[1])


UP, RIGHT, DOWN, LEFT = Point(0, -1), Point(1, 0), Point(0, 1), Point(-1, 0)
DIRS4 = [UP, RIGHT, DOWN, LEFT]
DIRS8 = [UP, Point(1, -1), RIGHT, Point(1, 1), DOWN, Point(-1, 1), LEFT, Point(-1, -1)]


class Grid:
    """Rectangular grid of characters, indexed as grid[Point(x, y)]."""

    def __init__(self, text: str) -> None:
        self.rows: list[list[str]] = [list(line) for line in lines(text)]

    @property
    def width(self) -> int:
        return len(self.rows[0]) if self.rows else 0

    @property
    def height(self) -> int:
        return len(self.rows)

    def __contains__(self, p: tuple[int, int]) -> bool:
        x, y = p
        return 0 <= y < len(self.rows) and 0 <= x < len(self.rows[y])

    def __getitem__(self, p: tuple[int, int]) -> str:
        x, y = p
        return self.rows[y][x]

    def __setitem__(self, p: tuple[int, int], c: str) -> None:
        x, y = p
        self.rows[y][x] = c

    def points(self) -> Iterator[Point]:
        """Every point, row by row."""
        for y, row in enumerate(self.rows):
            for x in range(len(row)):
                yield Point(x, y)

    def find(self, c: str) -> Point | None:
        """First point holding c, or None."""
        return next((p for p in self.points() if self[p] == c), None)

    def find_all(self, c: str) -> list[Point]:
        return [p for p in self.points() if self[p] == c]

    def neighbors(self, p: Point, dirs: list[Point] = DIRS4) -> list[Point]:
        """In-bounds points reachable from p using dirs (DIRS4 or DIRS8)."""
        return [n for d in dirs if (n := p + d) in self]

    def __str__(self) -> str:
        return "\n".join("".join(row) for row in self.rows)

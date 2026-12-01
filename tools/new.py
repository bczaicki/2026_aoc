"""Scaffold a day's directory and download its puzzle input.

Usage: uv run tools/new.py 3
"""

from __future__ import annotations

import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

YEAR = 2026
ROOT = Path(__file__).resolve().parent.parent

SOLUTION = '''\
"""Day {day}: {url}"""

import aoc


def part1(data: str) -> int:
    # Helpers: aoc.lines, aoc.blocks, aoc.ints, aoc.Grid, aoc.Point, aoc.DIRS4, ...
    return 0


def part2(data: str) -> int:
    return 0


if __name__ == "__main__":
    aoc.run(__file__, part1, part2)
'''

TEST = '''\
import pytest

from days.day{day:02d}.solution import part1, part2

# Paste the example from the puzzle description between the triple quotes.
EXAMPLE = """
""".strip("\\n")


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
'''


def write(path: Path, content: str) -> None:
    if path.exists():
        print(f"skip    {path.relative_to(ROOT)} (already exists)")
        return
    path.write_text(content)
    print(f"create  {path.relative_to(ROOT)}")


def session_cookie() -> str:
    if s := os.environ.get("AOC_SESSION"):
        return s.strip()
    f = ROOT / ".aoc-session"
    return f.read_text().strip() if f.exists() else ""


def fetch_input(day: int, out: Path) -> None:
    if out.exists():
        print(f"skip    {out.relative_to(ROOT)} (already exists)")
        return
    session = session_cookie()
    if not session:
        print(
            "input: no session cookie found; set AOC_SESSION or create .aoc-session,\n"
            f"       or paste your input into {out.relative_to(ROOT)} manually",
            file=sys.stderr,
        )
        return
    url = f"https://adventofcode.com/{YEAR}/day/{day}/input"
    req = urllib.request.Request(
        url,
        headers={
            "Cookie": f"session={session}",
            "User-Agent": os.environ.get("AOC_USER_AGENT", "aoc2026-python-scaffold"),
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            body = resp.read()
    except urllib.error.HTTPError as e:
        detail = e.read().decode(errors="replace").strip()
        print(f"input: GET {url}: {e.code} {e.reason}: {detail}", file=sys.stderr)
        return
    except urllib.error.URLError as e:
        print(f"input: GET {url}: {e.reason}", file=sys.stderr)
        return
    out.write_bytes(body)
    print(f"fetch   {out.relative_to(ROOT)} ({len(body)} bytes)")


def main() -> None:
    if len(sys.argv) != 2 or not sys.argv[1].isdigit() or not 1 <= int(sys.argv[1]) <= 25:
        sys.exit("usage: uv run tools/new.py N  (1-25)")
    day = int(sys.argv[1])
    url = f"https://adventofcode.com/{YEAR}/day/{day}"

    d = ROOT / "days" / f"day{day:02d}"
    d.mkdir(parents=True, exist_ok=True)
    write(d / "__init__.py", "")
    write(d / "solution.py", SOLUTION.format(day=day, url=url))
    write(d / "test_solution.py", TEST.format(day=day))
    fetch_input(day, d / "input.txt")
    print(f"\nPuzzle: {url}")


if __name__ == "__main__":
    main()

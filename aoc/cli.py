"""The `aoc` command: `uv run aoc <command> [day]`.

Day defaults to today's day of the month.
"""

from __future__ import annotations

import argparse
import datetime
import os
import shutil
import subprocess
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


def day_dir(day: int) -> Path:
    return ROOT / "days" / f"day{day:02d}"


def sh(*cmd: str) -> int:
    return subprocess.run(cmd, cwd=ROOT).returncode


# --- new ----------------------------------------------------------------------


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


def cmd_new(day: int) -> int:
    url = f"https://adventofcode.com/{YEAR}/day/{day}"
    d = day_dir(day)
    d.mkdir(parents=True, exist_ok=True)
    write(d / "__init__.py", "")
    write(d / "solution.py", SOLUTION.format(day=day, url=url))
    write(d / "test_solution.py", TEST.format(day=day))
    fetch_input(day, d / "input.txt")
    print(f"\nPuzzle: {url}")
    return 0


# --- the rest -----------------------------------------------------------------


def cmd_run(day: int, rest: list[str]) -> int:
    return sh(sys.executable, "-m", f"days.day{day:02d}.solution", *rest)


def cmd_test(day: int | None, rest: list[str]) -> int:
    target = [] if day is None else ["-v", str(day_dir(day).relative_to(ROOT))]
    return sh(sys.executable, "-m", "pytest", *target, *rest)


def cmd_watch(day: int, rest: list[str]) -> int:
    if not shutil.which("entr"):
        sys.exit("watch needs entr: brew install entr")
    files = [str(p) for d in (day_dir(day), ROOT / "aoc") for p in d.rglob("*.py")]
    test = [sys.executable, "-m", "pytest", "-v", str(day_dir(day)), *rest]
    return subprocess.run(
        ["entr", "-c", *test], input="\n".join(files), text=True, cwd=ROOT
    ).returncode


def cmd_lint() -> int:
    return sh(sys.executable, "-m", "ruff", "check", ".") or sh(
        sys.executable, "-m", "ruff", "format", "--check", "."
    )


def cmd_fmt() -> int:
    return sh(sys.executable, "-m", "ruff", "check", "--fix", ".") or sh(
        sys.executable, "-m", "ruff", "format", "."
    )


def parse_day(s: str) -> int:
    if not s.isdigit() or not 1 <= int(s) <= 25:
        raise argparse.ArgumentTypeError("day must be 1-25")
    return int(s)


def main() -> None:
    p = argparse.ArgumentParser(
        prog="aoc",
        description="Advent of Code helper. DAY defaults to today's day of the month.",
        epilog="Extra args are passed through, e.g. `aoc test 3 -k part2`, `aoc run 3 other.txt`.",
    )
    sub = p.add_subparsers(dest="cmd", required=True, metavar="command")
    day_help = "day number (default: today)"
    for name, help in [
        ("new", "scaffold days/dayNN and download input"),
        ("run", "run the solution against input.txt (with timing)"),
        ("test", "run that day's tests (`aoc test all` for every test)"),
        ("watch", "rerun tests on save (needs: brew install entr)"),
    ]:
        sp = sub.add_parser(name, help=help)
        sp.add_argument("day", nargs="?", default=None, help=day_help)
    sub.add_parser("lint", help="ruff check + format check")
    sub.add_parser("fmt", help="ruff format + autofix")

    args, rest = p.parse_known_args()

    if args.cmd in ("lint", "fmt"):
        sys.exit(cmd_lint() if args.cmd == "lint" else cmd_fmt())

    if args.cmd == "test" and args.day == "all":
        sys.exit(cmd_test(None, rest))
    try:
        day = parse_day(args.day) if args.day else datetime.date.today().day
    except argparse.ArgumentTypeError as e:
        p.error(str(e))

    if args.cmd == "new":
        sys.exit(cmd_new(day))
    if args.cmd == "run":
        sys.exit(cmd_run(day, rest))
    if args.cmd == "test":
        sys.exit(cmd_test(day, rest))
    sys.exit(cmd_watch(day, rest))


if __name__ == "__main__":
    main()

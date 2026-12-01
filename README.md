# Advent of Code 2026 — Python

Requires [uv](https://docs.astral.sh/uv/) (`brew install uv`). The first `uv run` creates `.venv` with pytest and ruff.

## Daily workflow

```sh
uv run aoc new 3     # creates days/day03/, downloads input.txt
# 1. paste the puzzle's example into EXAMPLE in days/day03/test_solution.py
# 2. set the expected answer in the parametrize table
uv run aoc test 3    # red -> write part1 -> green
uv run aoc run 3     # answers (and timing) for your real input
```

The day defaults to today's date, so during December `uv run aoc new`, `aoc test`, `aoc run` work on their own.

Each day is a package under `days/`:

| file               | what                                                  |
|--------------------|-------------------------------------------------------|
| `solution.py`      | `part1` / `part2` — your code goes here; runnable     |
| `test_solution.py` | parametrized example tests                            |
| `input.txt`        | your puzzle input (gitignored)                        |

Tests are skipped until you fill in the example and expected answer.
Extra args pass through: `uv run aoc test 3 -k part2`, `uv run aoc run 3 other.txt`. Also: `aoc test all`, `aoc watch` (needs `brew install entr`), `aoc lint`, `aoc fmt`; see `uv run aoc --help`.

## Downloading inputs

Log in at adventofcode.com, open dev tools → Application → Cookies, copy the `session` value, then:

```sh
echo 'YOUR_SESSION_VALUE' > .aoc-session   # gitignored
# or: export AOC_SESSION=...
```

Optionally set `AOC_USER_AGENT` to something with your contact info (AoC requests this for automated tools).
Without a session, `aoc new` still scaffolds the day and you can paste the input into `input.txt` yourself.

## Shared helpers — `aoc/`

- `aoc.lines(s)`, `aoc.blocks(s)` — split by line / blank line
- `aoc.ints(s)` — every integer in a string, e.g. `"x=3, y=-12"` → `[3, -12]`
- `aoc.Grid(s)` — `g[p]`, `g[p] = c`, `p in g`, `g.find`, `g.find_all`, `g.points()`, `g.neighbors(p, DIRS8)`
- `aoc.Point(x, y)` with `+`, `-`, `.manhattan()`; `UP`/`DOWN`/`LEFT`/`RIGHT`, `DIRS4`, `DIRS8`

Add your own as patterns repeat across days (and a test in `aoc/test_aoc.py`).

## Stdlib worth reaching for

- `collections`: `Counter`, `defaultdict`, `deque` (BFS)
- `itertools`: `combinations`, `permutations`, `product`, `pairwise`, `batched`, `accumulate`
- `functools.cache` for memoized recursion; `heapq` for Dijkstra
- `math.lcm`, `math.gcd`, `math.prod`; Python ints never overflow
- `re.findall`, structural `match` statements for parsing

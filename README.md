# Advent of Code 2026 — Python

Requires [uv](https://docs.astral.sh/uv/) (`brew install uv`). The first `uv run` creates `.venv` with pytest and ruff.

## Focus: skills that carry over to ML

AoC is the practice ground; the goal is fluency in the skills ML work leans on. Solve each day the
straightforward way first, then ask which of these the puzzle can exercise:

- **Think in arrays, not loops.** Parse grids straight into a NumPy array (`np.array([list(r) for r in lines])`),
  then use boolean masks, slicing, `np.roll`/shifted views for neighbors, `np.where`, `argwhere`.
  Rewrite a hot Python loop vectorized and compare the timings `aoc run` prints.
- **Broadcasting and shapes.** Pairwise distances (`a[:, None] - a[None, :]`), `einsum`, `axis=` reductions.
  Say each array's shape out loud — the same habit that prevents tensor shape bugs.
- **Linear algebra.** Systems of equations → `np.linalg.solve`; linear recurrences and "repeat N times"
  steps → matrix powers; cellular automata (Game of Life–style puzzles) → convolutions
  (`scipy.signal.convolve2d`), the same op a CNN layer does.
- **Graphs and search.** BFS/Dijkstra/A* and dynamic programming (Viterbi and beam search are DP and
  search over sequences); try `networkx` after writing it by hand once.
- **Optimization.** When a puzzle is "find the best X", frame it as an objective with constraints
  (integer programming via `scipy.optimize.milp`, or a hand-rolled search) before brute forcing.
- **Data wrangling.** Messy text → structured records → `Counter`/group-bys; reach for pandas when a
  puzzle is really a table.
- **Measure, don't guess.** Profile slow parts (`uv run python -m cProfile -s cumtime -m days.day03.solution`),
  and keep tests green while refactoring for speed — same loop as tuning a training pipeline.

NumPy and SciPy are installed; add more as you need them: `uv add networkx pandas`.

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

## Toolkit

- **NumPy**: `np.array`, masks, `np.argwhere`, `np.roll`, `np.pad`, `np.cumsum`, `np.einsum`, `np.linalg`
- **SciPy**: `signal.convolve2d`, `ndimage.label` (connected regions), `optimize`, `sparse.csgraph`
- `collections`: `Counter`, `defaultdict`, `deque` (BFS)
- `itertools`: `combinations`, `permutations`, `product`, `pairwise`, `batched`, `accumulate`
- `functools.cache` for memoized recursion; `heapq` for Dijkstra
- `math.lcm`, `math.gcd`, `math.prod`; Python ints never overflow
- `re.findall`, structural `match` statements for parsing

# Advent of Code 2026 — Go

## Daily workflow

```sh
make new DAY=3     # creates days/day03/, downloads input.txt
# 1. paste the puzzle's example into `example` in days/day03/solution_test.go
# 2. set the expected answer in the test table
make test DAY=3    # red -> write part1 -> green
make run DAY=3     # answer for your real input
make bench DAY=3   # optional: how fast is it?
```

`DAY` defaults to today's date, so during December `make new`, `make test`, `make run` work on their own.

Each day is a standalone `package main`:

| file               | what                                            |
|--------------------|-------------------------------------------------|
| `main.go`          | reads `input.txt`, prints both parts and timing |
| `solution.go`      | `part1` / `part2` — your code goes here         |
| `solution_test.go` | table-driven example tests + benchmarks         |
| `input.txt`        | your puzzle input (gitignored)                  |

Tests are skipped until you fill in the example and expected answer.
Run one test: `go test -v -run TestPart2 ./days/day03`.

## Downloading inputs

Log in at adventofcode.com, open dev tools → Application → Cookies, copy the `session` value, then:

```sh
echo 'YOUR_SESSION_VALUE' > .aoc-session   # gitignored
# or: export AOC_SESSION=...
```

Optionally set `AOC_USER_AGENT` to something with your contact info (AoC requests this for automated tools).
Without a session, `make new` still scaffolds the day and you can paste the input into `input.txt` yourself.

## Shared helpers — `internal/aoc`

- `aoc.Lines(s)`, `aoc.Blocks(s)` — split by line / blank line
- `aoc.Ints(s)` — every integer in a string, e.g. `"x=3, y=-12"` → `[3 -12]`
- `aoc.ParseGrid(s)`, `Grid.At/Set/InBounds/Find/Neighbors`, `aoc.Point`, `aoc.Dirs4`, `aoc.Dirs8`

Add your own as patterns repeat across days (and write a test in `aoc_test.go`).

## Go things worth learning along the way

- `go doc strings.Fields`, `go doc slices`, `go doc maps` — docs in your terminal
- `strings` (`Fields`, `Split`, `Cut`, `Contains`), `strconv.Atoi`, `fmt.Sscanf`
- `slices.Sort`, `slices.Contains`, `slices.Index`, `maps.Keys`
- `map[Point]bool` as a set; struct keys work in maps because structs are comparable
- `container/heap` for Dijkstra; `math/big` if numbers overflow `int`
- Table-driven tests (`t.Run`), benchmarks (`b.Loop()`), `go test -cover`
- `make lint` runs `gofmt` and `go vet`; most editors format on save with `gopls`

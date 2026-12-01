// Day 1: https://adventofcode.com/2026/day/1
package main

import (
	"flag"
	"fmt"
	"time"

	"aoc2026/internal/aoc"
)

func main() {
	path := flag.String("input", aoc.InputPath(), "path to puzzle input")
	flag.Parse()

	input := aoc.ReadInput(*path)

	start := time.Now()
	fmt.Printf("Part 1: %v  (%v)\n", part1(input), time.Since(start))

	start = time.Now()
	fmt.Printf("Part 2: %v  (%v)\n", part2(input), time.Since(start))
}

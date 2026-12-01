package aoc

import (
	"regexp"
	"strconv"
)

var intRe = regexp.MustCompile(`-?\d+`)

// Ints extracts every integer (including negatives) from s, ignoring any
// other characters. "x=3, y=-12" -> [3 -12].
func Ints(s string) []int {
	matches := intRe.FindAllString(s, -1)
	out := make([]int, 0, len(matches))
	for _, m := range matches {
		out = append(out, MustAtoi(m))
	}
	return out
}

// MustAtoi converts s to an int or panics.
func MustAtoi(s string) int {
	n, err := strconv.Atoi(s)
	if err != nil {
		panic(err)
	}
	return n
}

// Abs returns the absolute value of n.
func Abs(n int) int {
	if n < 0 {
		return -n
	}
	return n
}

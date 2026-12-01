// Package aoc holds small helpers shared across Advent of Code days.
package aoc

import (
	"os"
	"path/filepath"
	"runtime"
	"strings"
)

// ReadInput reads the file at path and returns its contents with trailing
// newlines removed. It panics on error — fine for puzzle code.
func ReadInput(path string) string {
	data, err := os.ReadFile(path)
	if err != nil {
		panic(err)
	}
	return strings.TrimRight(string(data), "\r\n")
}

// InputPath returns the path to input.txt next to the source file of the
// caller. This lets `go run ./days/day01` work from any directory.
func InputPath() string {
	_, file, _, ok := runtime.Caller(1)
	if !ok {
		return "input.txt"
	}
	return filepath.Join(filepath.Dir(file), "input.txt")
}

// Lines splits s into lines.
func Lines(s string) []string {
	return strings.Split(strings.ReplaceAll(s, "\r\n", "\n"), "\n")
}

// Blocks splits s into groups separated by blank lines.
func Blocks(s string) []string {
	return strings.Split(strings.ReplaceAll(s, "\r\n", "\n"), "\n\n")
}

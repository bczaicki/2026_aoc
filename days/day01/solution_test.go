package main

import (
	"os"
	"strings"
	"testing"

	"aoc2026/internal/aoc"
)

// Paste the example from the puzzle description between the backticks.
var example = strings.Trim(`
`, "\n")

func TestPart1(t *testing.T) {
	tests := []struct {
		name  string
		input string
		want  int
	}{
		{"example", example, 0}, // TODO: expected answer from the puzzle text
	}
	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			if tt.input == "" || tt.want == 0 {
				t.Skip("TODO: fill in example input and expected answer")
			}
			if got := part1(tt.input); got != tt.want {
				t.Errorf("part1() = %v, want %v", got, tt.want)
			}
		})
	}
}

func TestPart2(t *testing.T) {
	tests := []struct {
		name  string
		input string
		want  int
	}{
		{"example", example, 0}, // TODO: expected answer from the puzzle text
	}
	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			if tt.input == "" || tt.want == 0 {
				t.Skip("TODO: fill in example input and expected answer")
			}
			if got := part2(tt.input); got != tt.want {
				t.Errorf("part2() = %v, want %v", got, tt.want)
			}
		})
	}
}

func loadInput(b *testing.B) string {
	if _, err := os.Stat("input.txt"); err != nil {
		b.Skip("input.txt not found")
	}
	return aoc.ReadInput("input.txt")
}

func BenchmarkPart1(b *testing.B) {
	input := loadInput(b)
	for b.Loop() {
		part1(input)
	}
}

func BenchmarkPart2(b *testing.B) {
	input := loadInput(b)
	for b.Loop() {
		part2(input)
	}
}

package aoc

import (
	"slices"
	"testing"
)

func TestLinesAndBlocks(t *testing.T) {
	if got := Lines("a\nb\r\nc"); !slices.Equal(got, []string{"a", "b", "c"}) {
		t.Errorf("Lines = %q", got)
	}
	if got := Blocks("a\nb\n\nc"); !slices.Equal(got, []string{"a\nb", "c"}) {
		t.Errorf("Blocks = %q", got)
	}
}

// A table-driven test: the idiomatic Go testing pattern.
func TestInts(t *testing.T) {
	tests := []struct {
		in   string
		want []int
	}{
		{"", []int{}},
		{"1 2 3", []int{1, 2, 3}},
		{"x=3, y=-12", []int{3, -12}},
		{"Game 42: 7 red", []int{42, 7}},
	}
	for _, tt := range tests {
		t.Run(tt.in, func(t *testing.T) {
			if got := Ints(tt.in); !slices.Equal(got, tt.want) {
				t.Errorf("Ints(%q) = %v, want %v", tt.in, got, tt.want)
			}
		})
	}
}

func TestGrid(t *testing.T) {
	g := ParseGrid("#.\n.S")
	if g.Width() != 2 || g.Height() != 2 {
		t.Fatalf("size = %dx%d", g.Width(), g.Height())
	}
	s, ok := g.Find('S')
	if !ok || s != (Point{1, 1}) {
		t.Fatalf("Find(S) = %v, %v", s, ok)
	}
	if n := g.Neighbors(s, Dirs4); len(n) != 2 {
		t.Errorf("Neighbors4 = %v", n)
	}
	if n := g.Neighbors(s, Dirs8); len(n) != 3 {
		t.Errorf("Neighbors8 = %v", n)
	}
	if g.InBounds(Point{2, 0}) || g.InBounds(Point{0, -1}) {
		t.Error("InBounds accepted out-of-range point")
	}
	if got := g.String(); got != "#.\n.S" {
		t.Errorf("String = %q", got)
	}
}

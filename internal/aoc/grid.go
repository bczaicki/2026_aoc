package aoc

// Point is a 2D coordinate. X is the column, Y is the row (Y grows downward).
type Point struct{ X, Y int }

// Add returns p + q.
func (p Point) Add(q Point) Point { return Point{p.X + q.X, p.Y + q.Y} }

// Manhattan returns the Manhattan distance between p and q.
func (p Point) Manhattan(q Point) int { return Abs(p.X-q.X) + Abs(p.Y-q.Y) }

var (
	Up    = Point{0, -1}
	Down  = Point{0, 1}
	Left  = Point{-1, 0}
	Right = Point{1, 0}

	// Dirs4 are the orthogonal neighbors.
	Dirs4 = []Point{Up, Right, Down, Left}
	// Dirs8 adds the diagonals.
	Dirs8 = []Point{Up, {1, -1}, Right, {1, 1}, Down, {-1, 1}, Left, {-1, -1}}
)

// Grid is a rectangular grid of bytes, indexed as g[y][x].
type Grid [][]byte

// ParseGrid turns a block of text into a Grid.
func ParseGrid(s string) Grid {
	lines := Lines(s)
	g := make(Grid, len(lines))
	for i, line := range lines {
		g[i] = []byte(line)
	}
	return g
}

// Width returns the number of columns.
func (g Grid) Width() int {
	if len(g) == 0 {
		return 0
	}
	return len(g[0])
}

// Height returns the number of rows.
func (g Grid) Height() int { return len(g) }

// InBounds reports whether p lies inside the grid.
func (g Grid) InBounds(p Point) bool {
	return p.Y >= 0 && p.Y < len(g) && p.X >= 0 && p.X < len(g[p.Y])
}

// At returns the byte at p. It panics if p is out of bounds.
func (g Grid) At(p Point) byte { return g[p.Y][p.X] }

// Set stores b at p.
func (g Grid) Set(p Point, b byte) { g[p.Y][p.X] = b }

// Find returns the first point holding b, and whether it was found.
func (g Grid) Find(b byte) (Point, bool) {
	for y, row := range g {
		for x, c := range row {
			if c == b {
				return Point{x, y}, true
			}
		}
	}
	return Point{}, false
}

// Neighbors returns the in-bounds points reachable from p using dirs
// (usually Dirs4 or Dirs8).
func (g Grid) Neighbors(p Point, dirs []Point) []Point {
	out := make([]Point, 0, len(dirs))
	for _, d := range dirs {
		if n := p.Add(d); g.InBounds(n) {
			out = append(out, n)
		}
	}
	return out
}

// String renders the grid back to text (handy for debugging).
func (g Grid) String() string {
	var b []byte
	for i, row := range g {
		if i > 0 {
			b = append(b, '\n')
		}
		b = append(b, row...)
	}
	return string(b)
}

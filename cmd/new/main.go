// Command new scaffolds a day's directory and downloads its puzzle input.
//
//	go run ./cmd/new -day 3
package main

import (
	"embed"
	"errors"
	"flag"
	"fmt"
	"io"
	"net/http"
	"os"
	"path/filepath"
	"strings"
	"text/template"
	"time"
)

//go:embed templates/*.tmpl
var templates embed.FS

const year = 2026

type data struct {
	Day int
	URL string
}

func main() {
	day := flag.Int("day", 0, "day number (1-25)")
	flag.Parse()
	if *day < 1 || *day > 25 {
		fail(errors.New("usage: go run ./cmd/new -day N  (1-25)"))
	}

	d := data{Day: *day, URL: fmt.Sprintf("https://adventofcode.com/%d/day/%d", year, *day)}
	dir := filepath.Join("days", fmt.Sprintf("day%02d", *day))
	if err := os.MkdirAll(dir, 0o755); err != nil {
		fail(err)
	}

	files := map[string]string{
		"main.go.tmpl":          "main.go",
		"solution.go.tmpl":      "solution.go",
		"solution_test.go.tmpl": "solution_test.go",
	}
	for tmpl, out := range files {
		if err := render(tmpl, filepath.Join(dir, out), d); err != nil {
			fail(err)
		}
	}

	if err := fetchInput(*day, filepath.Join(dir, "input.txt")); err != nil {
		fmt.Fprintln(os.Stderr, "input:", err)
	}
	fmt.Printf("\nPuzzle: %s\n", d.URL)
}

func render(tmplName, outPath string, d data) error {
	if _, err := os.Stat(outPath); err == nil {
		fmt.Printf("skip    %s (already exists)\n", outPath)
		return nil
	}
	t, err := template.ParseFS(templates, "templates/"+tmplName)
	if err != nil {
		return err
	}
	f, err := os.Create(outPath)
	if err != nil {
		return err
	}
	defer f.Close()
	if err := t.Execute(f, d); err != nil {
		return err
	}
	fmt.Printf("create  %s\n", outPath)
	return nil
}

func fetchInput(day int, outPath string) error {
	if _, err := os.Stat(outPath); err == nil {
		fmt.Printf("skip    %s (already exists)\n", outPath)
		return nil
	}
	session := sessionCookie()
	if session == "" {
		return fmt.Errorf("no session cookie found; set AOC_SESSION or create .aoc-session,\n"+
			"       or paste your input into %s manually", outPath)
	}

	url := fmt.Sprintf("https://adventofcode.com/%d/day/%d/input", year, day)
	req, err := http.NewRequest(http.MethodGet, url, nil)
	if err != nil {
		return err
	}
	req.AddCookie(&http.Cookie{Name: "session", Value: session})
	ua := os.Getenv("AOC_USER_AGENT")
	if ua == "" {
		ua = "aoc2026-go-scaffold"
	}
	req.Header.Set("User-Agent", ua)

	client := &http.Client{Timeout: 15 * time.Second}
	resp, err := client.Do(req)
	if err != nil {
		return err
	}
	defer resp.Body.Close()
	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return err
	}
	if resp.StatusCode != http.StatusOK {
		return fmt.Errorf("GET %s: %s: %s", url, resp.Status, strings.TrimSpace(string(body)))
	}
	if err := os.WriteFile(outPath, body, 0o644); err != nil {
		return err
	}
	fmt.Printf("fetch   %s (%d bytes)\n", outPath, len(body))
	return nil
}

func sessionCookie() string {
	if s := os.Getenv("AOC_SESSION"); s != "" {
		return strings.TrimSpace(s)
	}
	b, err := os.ReadFile(".aoc-session")
	if err != nil {
		return ""
	}
	return strings.TrimSpace(string(b))
}

func fail(err error) {
	fmt.Fprintln(os.Stderr, err)
	os.Exit(1)
}

# Usage: make <target> [DAY=N]   (DAY defaults to today's day of month)
DAY ?= $(shell date +%-d)
PKG := ./days/day$(shell printf %02d $(DAY))

.PHONY: help new run test test-all bench lint watch

help:
	@echo "make new      DAY=N  scaffold days/dayNN and download input"
	@echo "make run      DAY=N  run the solution against input.txt"
	@echo "make test     DAY=N  run that day's tests (verbose)"
	@echo "make test-all        run every test in the repo"
	@echo "make bench    DAY=N  benchmark part1/part2 on the real input"
	@echo "make watch    DAY=N  rerun tests on save (needs: brew install entr)"
	@echo "make lint            gofmt + go vet (+ staticcheck if installed)"

new:
	go run ./cmd/new -day $(DAY)

run:
	go run $(PKG)

test:
	go test -v $(PKG)

test-all:
	go test ./...

bench:
	go test -run '^$$' -bench . -benchmem $(PKG)

lint:
	@out=$$(gofmt -l .); if [ -n "$$out" ]; then echo "gofmt needed:"; echo "$$out"; exit 1; fi
	go vet ./...
	@if command -v staticcheck >/dev/null; then staticcheck ./...; else echo "(staticcheck not installed: go install honnef.co/go/tools/cmd/staticcheck@latest)"; fi

watch:
	@command -v entr >/dev/null || { echo "install entr: brew install entr"; exit 1; }
	find $(PKG) internal -name '*.go' | entr -c go test -v $(PKG)

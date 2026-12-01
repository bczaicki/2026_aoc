# Usage: make <target> [DAY=N]   (DAY defaults to today's day of month)
DAY ?= $(shell date +%-d)
DD  := $(shell printf %02d $(DAY))
DIR := days/day$(DD)

.PHONY: help new run test test-all lint fmt watch

help:
	@echo "make new      DAY=N  scaffold days/dayNN and download input"
	@echo "make run      DAY=N  run the solution against input.txt (with timing)"
	@echo "make test     DAY=N  run that day's tests"
	@echo "make test-all        run every test in the repo"
	@echo "make watch    DAY=N  rerun tests on save (needs: brew install entr)"
	@echo "make lint            ruff check + format check"
	@echo "make fmt             ruff format + autofix"

new:
	uv run tools/new.py $(DAY)

run:
	uv run python -m days.day$(DD).solution

test:
	uv run pytest -v $(DIR)

test-all:
	uv run pytest

lint:
	uv run ruff check .
	uv run ruff format --check .

fmt:
	uv run ruff check --fix .
	uv run ruff format .

watch:
	@command -v entr >/dev/null || { echo "install entr: brew install entr"; exit 1; }
	find $(DIR) aoc -name '*.py' | entr -c uv run pytest -v $(DIR)

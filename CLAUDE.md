# The Langlands Map

A small, offline Python app that reaches the same number by different branches of mathematics and shows the working.

## Commands

- Install for development: `pip install -e ".[ui]"`
- Run: `python -m thelanglandsmap` (add `--plain` for text only)
- Test: `python -m unittest discover -s tests`

## Structure

- `src/thelanglandsmap/roads/`: one module per road. Each has `travel(p)`, returning the value and the steps of the working
- `src/thelanglandsmap/atlas.py`: the list of roads, with the view from each and the evidence for it
- `src/thelanglandsmap/app.py`: the Textual interface. It contains no mathematics

## Rules

Follow [CONTRIBUTING.md](CONTRIBUTING.md). Above all: roads never import one another, every claim is labelled honestly, and only material meant to be public is committed.

Milestones are in [ROADMAP.md](ROADMAP.md).

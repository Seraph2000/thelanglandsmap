# The Langlands Map

**One answer, many roads.**

The Langlands program is a web of deep links between branches of mathematics that look unrelated. This project is a small, growing map of those links. You pick a number, travel to it by different roads, and at each stop ask: *what can you see from here that you couldn't see before?*

It is for curious people. You don't need to know what a modular form is to start.

## What it does today (Milestone 0)

Pick a prime $p$ and reach the same number, $a_p$, in three ways:

| Road | What you do |
|---|---|
| Geometry | Count the points on $y^2 + y = x^3 - x^2 - 10x - 20$ modulo $p$ |
| Analysis | Read a coefficient from the modular form $\eta(z)^2\eta(11z)^2$ |
| Graph theory | Find an eigenvalue of a network with two stations |

For $p = 7$, all three arrive at $-2$. The roads share no code, so the agreement is not built in.

The demo covers the primes 2, 3, 5, 7 and 13. It checks the agreement for those primes and does not prove it in general. The proofs are in [REFERENCES.md](REFERENCES.md).

## Run it

You need Python 3.10 or later. In the project folder:

```
pip install ".[ui]"
python -m thelanglandsmap
```

Click a road or a prime, or use the arrow keys. Page Up and Page Down scroll the explanation. Press `q` to quit.

For plain text, with no extra packages, run `pip install .` and then:

```
python -m thelanglandsmap --plain --prime 7
```

Once installed, everything works offline.

## Built with

Python. The maths uses only the standard library, and the interface uses [Textual](https://textual.textualize.io).

- `src/thelanglandsmap/roads/`: one file per road
- `src/thelanglandsmap/atlas.py`: the map itself, with the evidence for each road
- `src/thelanglandsmap/app.py`: the interface
- `tests/`: run with `python -m unittest discover -s tests`

## What's next

See [ROADMAP.md](ROADMAP.md).

## Licence

[Apache 2.0](LICENSE)

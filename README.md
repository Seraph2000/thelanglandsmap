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

You need Python 3.10 or later. First get the code and open its folder:

```
git clone https://github.com/Seraph2000/thelanglandsmap.git
cd thelanglandsmap
```

**The interactive map**

```
pip install ".[ui]"
python -m thelanglandsmap
```

Click a road or a prime, or use the arrow keys. Page Up and Page Down scroll the explanation. Press `q` to quit.

**Plain text, with nothing to install**

```
cd src
python -m thelanglandsmap --plain --prime 7
```

**The tests**, from the project folder:

```
pip install -e ".[ui]"
python -m unittest discover -s tests
```

Installing needs a package index or mirror. After that, everything works offline.

## Technical specification

| | |
|---|---|
| Language | Python 3.10 or later |
| Maths | Standard library only, using exact integers and no floating point |
| Interface | [Textual](https://textual.textualize.io) 1.0 or later, in the terminal. Optional: without it, the app prints plain text |
| Storage | None. Everything is computed when you ask for it |
| Network | None at run time |
| Tests | `unittest`, including automated clicks and key presses |

### How it fits together

```
roads/geometry.py ─┐
roads/analysis.py ─┼─> atlas.py ─┬─> app.py       interactive map
roads/graphs.py   ─┘             └─> __main__.py  command line and plain text
```

- **Roads** (`src/thelanglandsmap/roads/`) hold the maths. Each has a function `travel(p)` that returns the value and the steps of the working. Roads never import one another.
- **The atlas** (`atlas.py`) lists the roads, with the view from each and the evidence for it.
- **The interface** (`app.py`) displays the atlas and contains no maths.

### How each road works

| Road | Method |
|---|---|
| Geometry | Tries every pair $(x, y)$ modulo $p$, adds the point at infinity, and takes $a_p = p + 1 - \#E(\mathbb{F}_p)$ |
| Analysis | Multiplies out $q\prod_{n \ge 1}(1-q^n)^2(1-q^{11n})^2$ as far as $q^p$ and reads the last coefficient |
| Graph theory | Builds the $p$-isogeny network of the two supersingular curves modulo 11, from the modular polynomial $\Phi_p$. The $2 \times 2$ matrix of edge counts has eigenvalues $p + 1$ and $a_p$ |

### Limits

- One curve and its modular form, both of level 11.
- Five primes: 2, 3, 5, 7 and 13. The prime 11 is left out because the curve behaves differently there.
- The methods are chosen for clarity, not speed. The graph road slows down quickly as $p$ grows.

## What's next

Next is a browser version of the map, still fully offline, with a picture for each road. After that comes a route finder, which works out the roads to an answer by itself, then lessons and more roads. See [ROADMAP.md](ROADMAP.md) for all ten milestones.

## Licence

[Apache 2.0](LICENSE)

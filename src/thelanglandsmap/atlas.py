"""The map: roads, the evidence for them, and the view from each."""

from collections.abc import Callable
from dataclasses import dataclass

from .roads import analysis, geometry, graphs

PRIMES = (2, 3, 5, 7, 13)  # 11 is special for this curve, so the demo skips it


@dataclass(frozen=True)
class Road:
    key: str
    branch: str
    action: str
    view: str
    evidence: str
    travel: Callable[[int], tuple[int, list[str]]]


ROADS = (
    Road(
        "geometry",
        "Geometry",
        "Count points on\ny² + y = x³ − x² − 10x − 20",
        "The meaning is plain: you are just counting solutions. "
        "But each prime is a fresh start, and big primes are slow.",
        "This is the definition of a_p, computed here in full.",
        geometry.travel,
    ),
    Road(
        "analysis",
        "Analysis",
        "Expand the modular form\nη(z)² η(11z)²",
        "One calculation gives the numbers for every prime at once. "
        "Nothing about it mentions a curve.",
        "Checked here for the primes shown. Proved elsewhere: Eichler (1954).",
        analysis.travel,
    ),
    Road(
        "graphs",
        "Graph theory",
        "Find an eigenvalue of\na two-station network",
        "The question becomes the shape of a tiny network, "
        "and the answer is an eigenvalue of a 2 × 2 matrix.",
        "Checked here for the primes shown. Proved elsewhere: see Mestre's "
        "'method of graphs' (1986), building on Eichler.",
        graphs.travel,
    ),
)

UNEXPLORED = ("Topology: modular symbols", "Algebra: quaternions")

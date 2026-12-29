"""Run with: python -m thelanglandsmap [--plain] [--prime 7]"""

import argparse
import sys

from .atlas import PRIMES, ROADS


def print_plain(p: int) -> None:
    print(f"THE LANGLANDS MAP: one answer, many roads (p = {p})")
    for road in ROADS:
        value, steps = road.travel(p)
        print(f"\n{road.branch}: {value}")
        for step in steps:
            print(f"  {step}")
        print(f"  View from here: {road.view}")
        print(f"  Evidence: {road.evidence}")


def main() -> None:
    parser = argparse.ArgumentParser(prog="thelanglandsmap", description=__doc__)
    parser.add_argument("--prime", type=int, choices=PRIMES, default=7)
    parser.add_argument("--plain", action="store_true", help="print text only")
    args = parser.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if not args.plain:
        try:
            import textual  # noqa: F401
        except ImportError:
            print("Textual is not installed, so here is the plain version.\n")
        else:
            from .app import LanglandsMap

            LanglandsMap(args.prime).run()
            return
    print_plain(args.prime)


if __name__ == "__main__":
    main()

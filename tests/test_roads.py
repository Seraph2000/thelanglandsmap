import subprocess
import sys
import unittest

from thelanglandsmap.atlas import PRIMES, ROADS
from thelanglandsmap.roads import analysis, geometry, graphs

# Published values of a_p for the level-11 form.
KNOWN = {2: -2, 3: -1, 5: 1, 7: -2, 13: 4}


class RoadTests(unittest.TestCase):
    def test_every_road_reaches_the_known_value(self):
        for p in PRIMES:
            for road in ROADS:
                with self.subTest(p=p, road=road.key):
                    self.assertEqual(road.travel(p)[0], KNOWN[p])

    def test_geometry_and_analysis_agree_further_out(self):
        series = analysis.q_expansion(100)
        for p in (q for q in range(2, 100) if all(q % d for d in range(2, q))):
            self.assertEqual(geometry.travel(p)[0], series[p])

    def test_modular_polynomial_for_two(self):
        # Phi_2(X, 0) = X^3 - 162000 X^2 + 8748000000 X - 157464000000000
        self.assertEqual(
            graphs.modular_polynomial_at(2, (0,))[0],
            [1, -162000, 8748000000, -157464000000000],
        )

    def test_network_rejects_eleven(self):
        with self.assertRaises(ValueError):
            graphs.edge_matrix(11)

    def test_plain_output_runs(self):
        run = subprocess.run(
            [sys.executable, "-m", "thelanglandsmap", "--plain"],
            capture_output=True, encoding="utf-8",
        )
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn("Graph theory: -2", run.stdout)


if __name__ == "__main__":
    unittest.main()

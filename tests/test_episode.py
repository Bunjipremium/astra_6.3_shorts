import unittest

import numpy as np

from src import traffic
from src.edit import clock, cues
from src.episode import DURATION, FPS, PREVIEW


class Experiment(unittest.TestCase):
    def test_comparison(self):
        for a, b in zip(traffic.run(False)[: 32 * traffic.HZ + 1], traffic.run(True)):
            np.testing.assert_array_equal(a.x, b.x)
            np.testing.assert_array_equal(a.v, b.v)
        np.testing.assert_array_equal(traffic.sample(32).a[1:], traffic.sample(32, True).a[1:])
        self.assertNotEqual(traffic.sample(32).a[0], traffic.sample(32, True).a[0])

    def test_physical_invariants(self):
        for experiment in (False, True):
            for state in traffic.run(experiment):
                self.assertGreater(state.gaps.min(), 1)
                self.assertAlmostEqual((state.gaps + traffic.CAR).sum(), traffic.LENGTH)
                self.assertGreaterEqual(state.v.min(), 0)

    def test_claims(self):
        self.assertAlmostEqual(traffic.sample(1.6).v[0] * 3.6, 9.72)
        self.assertLess(traffic.sample(41.5).v[0] * 3.6, 1.0)
        self.assertGreater(traffic.sample(38, True).gaps[0], 30.0)
        a, b = (traffic.sample(80, flag).v * 3.6 for flag in (False, True))
        self.assertEqual((a < 1.0).sum(), 8)
        self.assertEqual((b < 1.0).sum(), 0)
        self.assertAlmostEqual(b.min(), 25.8, places=1)

    def test_control_without_brake(self):
        state = traffic.sample(-1)
        np.testing.assert_allclose(
            traffic.acceleration(state.x, state.v, 1.9, False), 0, atol=1e-10
        )


class Cut(unittest.TestCase):
    def test_clock(self):
        self.assertGreater(DURATION, 60)
        for i in range(DURATION * FPS):
            t = i / FPS
            u = clock(t)
            self.assertLessEqual(u, traffic.END)
            if 33.1 <= t < 36.35:
                self.assertLess(traffic.sample(u).v[0] * 3.6, 1.0)
        self.assertEqual(clock(39.34), 32)
        self.assertEqual(clock(61), 80)

    def test_captions(self):
        for alternate in (False, True):
            last = 0
            for start, end, line in cues(alternate):
                self.assertLessEqual(last, start)
                self.assertGreater(end - start, 0.45)
                self.assertNotIn("|", line)
                last = end
            self.assertLessEqual(last, PREVIEW if alternate else DURATION)


if __name__ == "__main__":
    unittest.main()

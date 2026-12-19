"""Run with python -m unittest. Tests require no network connection."""
import unittest

import numpy as np

from radar import (SIGNAL, NO_SIGNAL, UNKNOWN, core_metrics, decide, identify,
                   january, march)
from reports import current_ts


class RadarTests(unittest.TestCase):
    def test_missing_and_below_threshold(self):
        grid, _, _ = march()
        empty = np.zeros_like(grid[2], dtype=bool)
        masked = identify(empty, empty, grid)
        observed = identify(~empty, empty, grid)
        self.assertEqual(decide(None, None)[:2], (UNKNOWN, UNKNOWN))
        self.assertEqual(decide(None, masked)[:2], (UNKNOWN, UNKNOWN))
        self.assertEqual(decide(None, observed)[:2], (NO_SIGNAL, NO_SIGNAL))

    def test_march_boundary(self):
        grid, _, scans = march()
        stats = [core_metrics(scan, grid) for scan in scans]
        self.assertEqual([s["pixels_inside"] for s in stats], [36, 2])
        self.assertLess(stats[1]["nearest_km"], 20)
        self.assertGreater(stats[1]["centroid_km"], 20)
        self.assertEqual(decide(*scans)[:2], (SIGNAL, NO_SIGNAL))
        self.assertEqual(decide(None, scans[1])[:2], (SIGNAL, SIGNAL))

    def test_ambiguous_link_keeps_proximity(self):
        x, y = np.meshgrid(np.arange(-30,31), np.arange(-30,31))
        def scan(*locations):
            mask = np.zeros_like(x, dtype=bool)
            for i in locations:
                mask[30:32, i+30:i+32] = True
            return identify(np.ones_like(mask), mask, (x, y, np.hypot(x,y)))
        self.assertEqual(decide(scan(10,18), scan(14))[:2], (SIGNAL, SIGNAL))
        self.assertEqual(decide(scan(17), scan(10))[:2], (SIGNAL, SIGNAL))
        self.assertEqual(decide(scan(10), scan(14))[:2], (SIGNAL, NO_SIGNAL))

    def test_january(self):
        hours = january()
        self.assertEqual(len(hours), 744)
        self.assertEqual(hours.proximity.value_counts().to_dict(),
                         {SIGNAL:107, NO_SIGNAL:340, UNKNOWN:297})
        self.assertEqual(hours.motion.eq(SIGNAL).sum(), 94)
        self.assertTrue(hours.proximity.eq(UNKNOWN).equals(hours.motion.eq(UNKNOWN)))

    def test_weather_codes(self):
        for sample in ("TS", "-TSRA", "+TSRA", "TS VCSH"):
            self.assertTrue(current_ts(sample))
        for sample in ("VCTS", "RETSRA", "RETS", "CAVOK TEMPO TSRA", "RA RMK TS"):
            self.assertFalse(current_ts(sample))


if __name__ == "__main__":
    unittest.main()

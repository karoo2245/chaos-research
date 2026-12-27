"""Regression checks against the author's reported statistics."""
import csv
import math
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results" / "reproduced"

def rows(name):
    with (OUT / name).open(newline="") as f:
        return list(csv.DictReader(f))

class ResultsTest(unittest.TestCase):
    def test_ensemble(self):
        raw = rows("ensemble.csv")
        self.assertEqual(len(raw), 10000)
        rs = rows("ensemble_summary.csv")
        self.assertEqual(len(rs), 4)
        for row, mean, median, p5, p95 in zip(rs, [7.40,17.38,27.34,37.32], [7,17,27,37],[6,16,26,36],[9,19,29,39]):
            self.assertEqual(int(row["sample_size"]), 10000)
            self.assertEqual(int(row["crossed"]), 10000)
            self.assertAlmostEqual(float(row["mean"]), mean, delta=.01)
            self.assertEqual(float(row["median"]), median)
            self.assertEqual(float(row["p5"]), p5)
            self.assertEqual(float(row["p95"]), p95)

    def test_parameter_sweep(self):
        rs = rows("parameter_sweep.csv")
        self.assertEqual(len(rs), 28)
        self.assertEqual(sum(int(r["sample_size"]) for r in rs), 140000)
        expected = {3.6:[23,61,98,136], 3.7:[12,31,50,70], 3.9:[9,22,36,50], 4.0:[7,17,27,37]}
        errors = []
        for i, row in enumerate(rs):
            r, l = float(row["r"]), float(row["lyapunov"])
            med, pred = float(row["median_horizon"]), float(row["predicted_horizon"])
            if r in expected:
                self.assertGreater(l, 0)
                self.assertEqual(int(row["crossed_count"]), 5000)
                self.assertEqual(med, expected[r][i % 4])
                errors.append(abs(med - pred))
            else:
                self.assertLess(l, 0)
                self.assertEqual(int(row["crossed_count"]), 0)
                self.assertTrue(math.isnan(med) and math.isnan(pred))
        self.assertEqual(len(errors), 16)
        self.assertAlmostEqual(sum(errors)/len(errors), 1.21, delta=.02)

if __name__ == "__main__":
    unittest.main()

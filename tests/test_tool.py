import math
import unittest
from tool import simulate

class MonteCarloTests(unittest.TestCase):
    def test_reproducibility(self):
        args = (1000, 42, 1000, 1e-9, 0.05, 140000, 180000)
        self.assertEqual(simulate(*args), simulate(*args))
    def test_zero_tolerance(self):
        result = simulate(10, 4, 1000, 1e-9, 0, 100000, 200000)
        self.assertAlmostEqual(result['mean_hz'], 1/(2*math.pi*1000*1e-9))
        self.assertEqual(result['yield_fraction'], 1)
    def test_quantile_order(self):
        result = simulate(1000, 42, 1000, 1e-9, 0.05, 140000, 180000)
        self.assertLessEqual(result['p05_hz'], result['p50_hz'])
        self.assertLessEqual(result['p50_hz'], result['p95_hz'])
    def test_invalid_tolerance(self):
        with self.assertRaises(ValueError):
            simulate(10, 4, 1000, 1e-9, 1, 100000, 200000)

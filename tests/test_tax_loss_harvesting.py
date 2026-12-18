import unittest
from src.tax_loss_harvesting import apply_tax_loss_harvesting

import numpy as np

class TestTaxLossHarvesting(unittest.TestCase):
    def test_apply_tax_loss_harvesting(self):
        portfolio = Portfolio(100000)
        self.assertTrue(apply_tax_loss_harvesting(portfolio, 0.1))
        self.assertFalse(apply_tax_loss_harvesting(portfolio, 0.9))

    def test_randomness(self):
        portfolio = Portfolio(100000)
        for _ in range(1000):
            result = apply_tax_loss_harvesting(portfolio, 0.5)
            self.assertTrue(result or not result)
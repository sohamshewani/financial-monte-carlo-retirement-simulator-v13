import unittest
from src.portfolio import Portfolio

class TestPortfolio(unittest.TestCase):
    def setUp(self):
        self.portfolio = Portfolio(100000)

    def test_add_asset(self):
        self.portfolio.add_asset('StockA', 0.5)
        self.portfolio.add_asset('StockB', 0.5)
        self.assertEqual(len(self.portfolio.assets), 2)

    def test_simulate_returns(self):
        self.portfolio.add_asset('StockA', 0.5)
        self.portfolio.add_asset('StockB', 0.5)
        self.portfolio.simulate_returns(np.array([0.01, -0.01]))
        self.assertEqual(self.portfolio.portfolio_value, 100000 * (1 + 0.5 * 0.01 + 0.5 * -0.01))
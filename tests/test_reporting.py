import unittest
from src.reporting import generate_report

from matplotlib.figure import Figure

class TestReporting(unittest.TestCase):
    def test_generate_report(self):
        portfolio = Portfolio(100000)
        portfolio.add_asset('StockA', 0.5)
        portfolio.add_asset('StockB', 0.5)
        results = simulate_portfolio(portfolio, 10, 1000)
        fig: Figure = generate_report(portfolio, results)
        self.assertIsInstance(fig, Figure)
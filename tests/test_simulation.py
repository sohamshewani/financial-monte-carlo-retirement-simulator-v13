import unittest
from src.simulation import simulate_portfolio
import pandas as pd

from numpy.random import default_rng

class TestSimulation(unittest.TestCase):
    def test_simulate_portfolio(self):
        portfolio = Portfolio(100000)
        portfolio.add_asset('StockA', 0.5)
        portfolio.add_asset('StockB', 0.5)
        results = simulate_portfolio(portfolio, 10, 1000)
        self.assertIsInstance(results, pd.DataFrame)
        self.assertEqual(results.shape[0], 10 * 1000)
        self.assertTrue((results['Year'] >= 1).all())
        self.assertTrue((results['Year'] <= 10).all())

    def test_plot_simulation_results(self):
        portfolio = Portfolio(100000)
        portfolio.add_asset('StockA', 0.5)
        portfolio.add_asset('StockB', 0.5)
        results = simulate_portfolio(portfolio, 10, 1000)
        plot_simulation_results(results)
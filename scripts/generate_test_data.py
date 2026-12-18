import numpy as np
import pandas as pd

from src.portfolio import Portfolio

if __name__ == '__main__':
    portfolio = Portfolio(50000)
    portfolio.add_asset('StockA', 0.5)
    portfolio.add_asset('StockB', 0.5)
    random_returns = np.random.randn(30) * 0.1 + 0.05
    portfolio.simulate_returns(random_returns)
    
    results = simulate_portfolio(portfolio, 30, 1000)
    results.to_csv('test_data.csv', index=False)
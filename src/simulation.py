import numpy as np
import pandas as pd
from typing import Dict
from src.portfolio import Portfolio

from matplotlib import pyplot as plt

def simulate_portfolio(portfolio: Portfolio, years: int, num_sims: int) -> pd.DataFrame:
    all_returns = []
    for _ in range(num_sims):
        random_returns = np.random.randn(years) * 0.1 + 0.05
        portfolio.simulate_returns(random_returns)
        all_returns.append(portfolio.portfolio_value)

    return pd.DataFrame({'Year': range(1, years + 1), 'Simulation': all_returns})

def plot_simulation_results(results: pd.DataFrame) -> None:
    results.groupby('Year').mean().plot()
    plt.xlabel('Year')
    plt.ylabel('Portfolio Value')
    plt.title('Portfolio Value Over Time')
    plt.show()
import matplotlib.pyplot as plt
from typing import Dict
from src.portfolio import Portfolio
from src.simulation import simulate_portfolio

from matplotlib import rcParams
rcParams['font.family'] = 'serif'

def generate_report(portfolio: Portfolio, results: pd.DataFrame) -> None:
    # Rebalance the portfolio to the initial weights
    initial_weights = [weight for _, weight in portfolio.get_weights()]
    portfolio.rebalance(initial_weights)
    
    plt.figure(figsize=(12, 8))
    plt.plot(results['Year'], results['Simulation'], label='Simulated Portfolio Value')
    plt.plot(results.groupby('Year').mean(), label='Average Portfolio Value', color='red')
    plt.fill_between(results['Year'], results['Simulation'].quantile(0.25), results['Simulation'].quantile(0.75), color='blue', alpha=0.3, label='Quartiles')
    plt.xlabel('Year')
    plt.ylabel('Portfolio Value')
    plt.title('Portfolio Value Over Time')
    plt.legend()
    plt.show()
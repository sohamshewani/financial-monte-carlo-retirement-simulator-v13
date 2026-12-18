## API Reference

### Portfolio

- `add_asset(asset: str, weight: float)`: Adds an asset to the portfolio with a given weight.
- `simulate_returns(returns: np.ndarray)`: Simulates portfolio returns based on given returns.
- `rebalance(new_weights: List)`: Rebalances the portfolio to new weights.
- `get_weights()`: Returns the current weights of the assets in the portfolio.

### Simulation

- `simulate_portfolio(portfolio: Portfolio, years: int, num_sims: int) -> pd.DataFrame`: Simulates the portfolio over a given number of years and simulations.
- `plot_simulation_results(results: pd.DataFrame)`: Plots the simulation results.

### Tax Loss Harvesting

- `apply_tax_loss_harvesting(portfolio: Portfolio, threshold: float) -> bool`: Applies tax loss harvesting strategy to the portfolio.

### Reporting

- `generate_report(portfolio: Portfolio, results: pd.DataFrame)`: Generates a report from the simulation results and portfolio state.
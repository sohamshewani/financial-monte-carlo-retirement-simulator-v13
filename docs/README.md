## Overview

This document provides a detailed guide for using the Financial Monte Carlo Retirement Simulator.

## Installation

### Prerequisites

- Python 3.8+
- `numpy`
- `pandas`
- `matplotlib`

### Installation

To install the required dependencies, run:

```bash
pip install -r requirements.txt
```

## Usage

### Running Simulations

To run simulations, follow these steps:

1. Generate test data using `scripts/generate_test_data.py`.
2. Run the simulations using `scripts/run_simulations.sh` with the generated data.

### Generating Reports

To generate reports, use `scripts/generate_reports.py`.

### Arguments

- `--data`: Path to the simulation results CSV file.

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
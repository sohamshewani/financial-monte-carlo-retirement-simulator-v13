import numpy as np
from typing import List

class Portfolio:
    def __init__(self, initial_investment: float):
        self._portfolio_value = initial_investment
        self._assets = []
        self._returns = []

    @property
    def portfolio_value(self) -> float:
        return self._portfolio_value

    @property
    def assets(self) -> List:
        return self._assets

    def add_asset(self, asset: str, weight: float):
        self._assets.append((asset, weight))

    def simulate_returns(self, returns: np.ndarray) -> None:
        self._returns = returns
        self._portfolio_value = self._portfolio_value * (1 + np.sum(self._assets[i][1] * returns[i] for i in range(len(self._assets))))

    def rebalance(self, new_weights: List) -> None:
        total_weight = sum(new_weights)
        if total_weight != 1:
            raise ValueError("New weights must sum to 1.")
        self._assets = [(asset, weight) for asset, weight in zip(self._assets, new_weights)]

    def get_weights(self) -> List:
        return [weight for _, weight in self._assets]
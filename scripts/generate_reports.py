import pandas as pd
import matplotlib.pyplot as plt
from src.portfolio import Portfolio
from src.reporting import generate_report

import argparse

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generate reports from simulation results.')
    parser.add_argument('-d', '--data', type=str, required=True, help='Path to simulation results CSV file')
    args = parser.parse_args()

    results = pd.read_csv(args.data)
    portfolio = Portfolio(50000)
    generate_report(portfolio, results)
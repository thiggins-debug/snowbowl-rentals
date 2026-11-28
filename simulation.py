"""Estimate how many adult ski sets to have ready on a busy day."""

import random
from pathlib import Path

MIN_REQUESTS = 8  # Fewest adult ski sets requested on a simulated busy day.
MAX_REQUESTS = 24  # Most sets requested on a simulated busy day.
STOCK_OPTIONS = (12, 15, 18, 21, 24)  # Opening stock levels to compare, in sets.
TRIALS = 1000  # Number of busy days simulated for each stock level.
TARGET = 1.0  # Maximum acceptable average number of unfilled requests per day.
SEED = 42  # Replay the same demand for each option so comparisons are fair.


def simulate_day(stock, rng):
    """Return the number of one-set requests the shop cannot fill in one day."""
    requests = rng.randint(MIN_REQUESTS, MAX_REQUESTS)
    return max(0, requests - stock)


def average_unfilled(stock):
    """Average the number of missed requests over many busy days."""
    rng = random.Random(SEED)
    total = 0
    for day in range(TRIALS):
        total += simulate_day(stock, rng)
    return total / TRIALS


def run_simulation():
    print(f"\nAdult ski rentals over {TRIALS:,} simulated busy days")
    print(f"{'Sets ready':>10}  {'Avg unfilled requests per day':>29}")
    results = []
    recommended = None
    for stock in sorted(STOCK_OPTIONS):
        average = average_unfilled(stock)
        results.append((stock, average))
        print(f"{stock:>10}  {average:>29.2f}")
        if recommended is None and average <= TARGET:
            recommended = stock

    if recommended is None:
        print(f"No stock level met the target of {TARGET:g} missed requests per day.")
    else:
        print(f"Recommendation: have {recommended} adult ski sets ready per busy day.")

    

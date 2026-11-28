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



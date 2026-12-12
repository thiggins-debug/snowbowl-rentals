import random
import matplotlib.pyplot as plt

STOCK_OPTIONS = [12, 15, 18, 21, 24]
TRIALS = 1000
TARGET = 1


# Count missed requests across the same list of busy days for one stock level.
def average_unfilled(stock, requests):
    missed = 0
    for demand in requests:
        if demand > stock:
            missed += demand - stock
    return missed / len(requests)


# Draw demand once per day and compare the five opening inventories.
def run_simulation():
    requests = []
    for day in range(TRIALS):
        requests.append(random.randint(8, 24))
    averages = []
    recommended = 0
    print(f"\nAdult ski rentals over {TRIALS:,} simulated busy days")
    print("Opening stock | Missed requests per day")
    for stock in STOCK_OPTIONS:
        average = average_unfilled(stock, requests)
        averages.append(average)
        print(f"{stock:13} | {average:.2f}")
        if recommended == 0 and average <= TARGET:
            recommended = stock
    print(f"Recommendation: have {recommended} adult ski sets ready per busy day.")
    save_chart(averages)


# Save the comparison chart with the owner's one-missed-request target.
def save_chart(averages):
    plt.figure(figsize=(8, 4.5))
    plt.bar(STOCK_OPTIONS, averages, width=1.7, color="#28786e")
    plt.axhline(TARGET, color="#995012", linestyle="--", label="Target: one missed request per day")
    plt.title(f"Missed adult ski rentals across {TRIALS:,} simulated busy days")
    plt.xlabel("Adult ski sets ready at opening (sets)")
    plt.ylabel("Average missed requests per day")
    plt.xticks(STOCK_OPTIONS)
    plt.legend()
    plt.tight_layout()
    plt.savefig("simulation_results.png")
    plt.close()
    print("Saved simulation_results.png in the project folder.")

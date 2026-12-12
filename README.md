# SnowBowl Montana Rental Shop

## Business Problem

A rental clerk needs to see which ski sets are available, check out gear, and total the day's rental charges. The owner also needs to know which gear gets used most often. The included prices, customers, and rentals are fictional class examples.

## Business Question

Which ski sets do customers rent most, and how many adult sets should the shop prepare for a busy day?

## What to Install

- **Python 3.10 or newer** runs the program. [Download Python](https://www.python.org/downloads/)
- **Git** downloads the repository in step 1. [Download Git](https://git-scm.com/downloads)
- **Matplotlib** creates the charts and is the only extra Python package the app uses. Install it in step 2 before starting the program.

## How to Run

These steps are for Windows. If you downloaded the ZIP, extract it, open PowerShell in the folder containing `main.py`, and start at step 2. Keep the terminal in that folder while using the app. Install Python and Git from the links above, then open PowerShell. Run each command on its own line.

1. Clone the repository and enter the project folder.

   ```powershell
   git clone https://github.com/thiggins-debug/snowbowl-rentals.git
   cd snowbowl-rentals
   ```

2. Install Matplotlib using the same Python that will run the app.

   ```powershell
   python -m pip install matplotlib
   ```

3. Start the rental shop from the project folder.

   ```powershell
   python main.py
   ```

4. Type a menu number and press Enter. Choose **7** to save your work and exit.

## Menu Options

1. **View equipment.** See the daily rate, fleet size, and available sets.
2. **Add equipment.** Add a new type or restock an existing type. For example, entering `Adult Ski Set` adds stock to `adult_ski_set`.
3. **Record a rental.** Enter the equipment, customer, start date, number of sets, and rental length. The charge equals the daily rate multiplied by sets and days. A successful checkout reduces available stock.
4. **Close the day.** Enter a checkout date to see its sets and charges. This saves both files and keeps the menu open. Staff can run it again safely. Closing summarizes checkouts only. The app does not track returns.
5. **View rental report.** See all recorded rentals, total and average charges, sets by type, and the most-rented equipment.
6. **Run simulation.** Compare five possible opening stocks and generate the simulation chart.
7. **Save and exit.** Write stock and rental records to CSV and close the app.
8. **Create rental charts.** Refresh both checkout charts using all rentals currently in the app.

## Files

| File | Purpose |
| --- | --- |
| `main.py` | Runs the menu, validates entries, manages inventory and rentals, and saves both CSV files. |
| `reports.py` | Calculates rental totals, summarizes the selected day, and creates checkout charts. |
| `simulation.py` | Generates busy-day demand, compares opening stocks, and plots missed requests. |
| `equipment.csv` | Stores each type's daily price, total stock, and available stock. |
| `rentals.csv` | Stores checkout dates, customers, equipment, quantities, days, and charges. |
| `sets_by_equipment.png` | Shows total sets checked out by equipment type. |
| `sets_by_day.png` | Shows sets checked out on each recorded date. |
| `simulation_results.png` | Shows average missed requests under each opening stock. |
| `.gitignore` | Lists local files Git should leave out. |

## Charts

The demo starts with 15 rentals across seven days, November 16–22, 2026. Customers checked out 26 sets for $1,210.00 in rental charges.

![Sets checked out by equipment type, November 16–22](sets_by_equipment.png)

Adult sets accounted for 13 of 26 checkouts, compared with eight junior and five performance sets. Adult sets are the first type to check when planning stock.

![Sets checked out on each rental date, November 16–22](sets_by_day.png)

Saturday, November 21 had eight pickups, twice Friday's four. A clerk planning a similar Saturday could stage gear before opening. One sample week is too short to establish a seasonal pattern.

## Simulation

How many adult sets should be ready at opening? Each run draws 1,000 busy days of demand. Each whole number from 8 to 24 requests is equally likely. Every opening stock faces the same 1,000 days within that run. If 23 people request sets and the shop opens with 21, two requests go unfilled.

![Average missed adult ski rental requests by opening stock](simulation_results.png)

Recommend the smallest stock that averages at most one missed request per busy day. In the pictured run, 18 sets missed 1.16 requests per day, 21 missed 0.33, and 24 missed none. Having **21 adult sets ready** met the target while saving storage and preparation for three sets compared with opening with 24. The shop starts with 15 adult sets in its sample fleet, so the owner would need six more to reach 21 even if all 15 were available.

The simulation assumes each customer needs one set and demand stays within the chosen range. A powder day with more than 24 requests would change the result. Record turned-away customers alongside completed rentals to improve the estimate.

## Author

Teddy Higgins

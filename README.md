# SnowBowl Montana Rental Shop

## Business Problem

A ski rental shop needs to track its equipment and customer rentals. This app
keeps the records in one place so employees can see what equipment is available,
record rentals, and save their work for the next time they open the program.
Prices and starting quantities are sample data, not actual SnowBowl data.

## Business Question

Which types of ski equipment are rented the most, and how much equipment should
the shop keep available?

## How to Run

1. Open the project folder in VS Code.
2. Keep main.py, simulation.py, equipment.csv, and rentals.csv in the same folder.
3. Open the terminal and run `python main.py`.
4. Choose an option from the menu.
5. Choose **7. Save and exit** to save equipment and rentals before closing.

Install matplotlib once with `python -m pip install matplotlib` before creating charts.

## Menu Options

1. View equipment — shows prices, total quantities, and available quantities.
2. Add equipment — adds a new equipment type or restocks an existing type.
3. Record a rental — records a customer's rental and lowers available quantity.
4. Close the day — planned for a later update; currently shows Coming soon.
5. View rental report — shows rental count, sets rented, total and average charges, most-rented equipment, sets per equipment type, and rental details.
6. Run simulation — compares adult ski stock levels, recommends one, and saves the results chart.
7. Save and exit — saves both CSV files and closes the program.
8. Create rental charts — saves two PNGs using all rentals currently in the app.

## Files

- `main.py` — runs the menu, manages equipment, records rentals, and loads and saves data.
- `simulation.py` — simulates busy days and compares opening stock levels.
- `simulation_results.png` — shows the average missed requests for each stock level.
- `equipment.csv` — stores equipment names, daily prices, total quantities, and available quantities.
- `rentals.csv` — stores each rental's date, customer, equipment, quantity, days, and total cost.
- `README.md` — explains the project and how to use it.
- `sets_by_equipment.png` — bar chart of sets rented per equipment type.
- `sets_by_day.png` — line chart of sets checked out on each recorded rental date.

## Charts

These examples use fictional rentals. Choose option 8 after recording rentals to update both images with your shop's figures.

![Sets rented by equipment type](sets_by_equipment.png)

Adult ski sets account for five of the nine sample checkouts, making them the first type to check when planning restocks.

![Sets checked out by rental start date](sets_by_day.png)

Five sets went out on November 15, the busiest sample day, so the shop would have needed five sets ready for pickup.

## Simulation

**Business question.** How many adult ski sets should the shop have ready on a busy day?
Adult sets were the most-rented type in the sample report.

| Planning question | SnowBowl model |
| --- | --- |
| What does the owner choose? | Have 12, 15, 18, 21, or 24 adult sets ready at opening. |
| What is random? | Daily demand ranges from 8 to 24 one-set requests. Each whole number is equally likely. |
| What do we measure? | Requests the shop cannot fill after all available sets are rented. |
| What is good enough? | Choose the smallest tested stock with at most one missed request per day on average. |

Option 6 tests each stock level against the same 1,000 randomly generated busy days.
It leaves the shop’s inventory and rental records alone.

![Average missed requests by opening stock, with a target of one per day](simulation_results.png)

**Recommendation.** Have 21 adult ski sets ready at opening. With 18 sets, the shop
missed 1.20 requests per day on average. With 21, that fell to 0.32. Keeping 24
filled every simulated request, but the shop would need to store and maintain
three more sets to serve about one extra renter every three busy days.

**Assumption.** The 8–24 range is a planning estimate. Actual demand could exceed
24 after fresh snow. Checking real busy-day requests, including renters turned
away, would help the shop update the range.

## Author

Teddy Higgins

## Test Saving

1. Run the app and choose 3 to record a rental.
2. Enter `adult_ski_set`, `Test Customer`, `2026-11-15`, `2`, and `1`.
3. Choose 5. The new rental should cost $80.00.
4. Choose 7 to save and exit.
5. Open both CSV files in VS Code. With the original sample data, adult ski
   availability should be 11, and rentals.csv should contain the rental.
6. Run the app again and choose 1 and 5. The equipment change and rental should
   still be there. Choose 7 to exit.

The starter rentals.csv contains only headers. Each new valid rental lowers
availability again. Unknown equipment, blank customers, invalid dates, zero or
negative quantities/days, and rentals exceeding availability are rejected.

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
2. Keep main.py, equipment.csv, and rentals.csv in the same folder.
3. Open the terminal and run `python main.py`.
4. Choose an option from the menu.
5. Choose **7. Save and exit** to save equipment and rentals before closing.

The program uses Python's standard library. No extra packages are needed.

## Menu Options

1. View equipment — shows prices, total quantities, and available quantities.
2. Add equipment — adds a new equipment type or restocks an existing type.
3. Record a rental — records a customer's rental and lowers available quantity.
4. Close the day — planned for a later update; currently shows Coming soon.
5. View rental report — shows rental records and total rental charges.
6. Run simulation — planned for a later update; currently shows Coming soon.
7. Save and exit — saves both CSV files and closes the program.

## Files

- `main.py` — runs the menu, manages equipment, records rentals, and loads and saves data.
- `equipment.csv` — stores equipment names, daily prices, total quantities, and available quantities.
- `rentals.csv` — stores each rental's date, customer, equipment, quantity, days, and total cost.
- `README.md` — explains the project and how to use it.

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

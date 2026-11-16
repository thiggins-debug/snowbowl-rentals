# Teddy Higgins
# SnowBowl Montana Rental Shop - Week 2
# These are sample prices and quantities, not actual SnowBowl data.
# Data is only stored while the program is running this week.

import csv
from pathlib import Path

# Find the CSV files beside this script, even from a different working folder.
folder = Path(__file__).parent
equipment = {}


def load_equipment():
    equipment.clear()
    with open(folder / "equipment.csv", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            equipment[row["name"]] = {
                "price": float(row["price"]),
                "total": int(row["total"]),
                "available": int(row["available"])
            }


def save_equipment():
    with open(folder / "equipment.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["name", "price", "total", "available"])
        for name, item in equipment.items():
            writer.writerow([name, item["price"], item["total"], item["available"]])


# Prints all the menu options from the app plan.
def show_menu():
    print("\n--- SnowBowl Montana Rental Shop ---")
    print("1. View equipment")
    print("2. Add equipment")
    print("3. Record a rental")
    print("4. Close the day")
    print("5. View rental report")
    print("6. Run simulation")
    print("7. Save and exit")


# Prints each equipment type and all of its details.
def view_equipment():
    print("\n--- Equipment ---")
    for name in equipment:
        item = equipment[name]
        print("\nEquipment:", name)
        print(f"Daily price: ${item['price']:.2f}")
        print("Total quantity:", item["total"])
        print("Available quantity:", item["available"])


# Keeps asking until the user enters a positive whole number.
def get_quantity():
    while True:
        try:
            quantity = int(input("Number of sets to add: "))
            if quantity > 0:
                return quantity
            else:
                print("Enter a whole number greater than zero.")
        except ValueError:
            print("Please enter a whole number, like 5.")


# Restocks an existing type or adds a new type with its price and quantity.
def add_equipment():
    name = input("Equipment name: ").strip().lower().replace(" ", "_")
    while name == "":
        print("The name cannot be blank.")
        name = input("Equipment name: ").strip().lower().replace(" ", "_")

    if name in equipment:
        quantity = get_quantity()
        equipment[name]["total"] += quantity
        equipment[name]["available"] += quantity
        print("Equipment quantity updated.")
    else:
        while True:
            try:
                price = float(input("Daily rental price: $"))
                if 0 < price < float("inf"):
                    break
                else:
                    print("Enter a positive, finite price.")
            except ValueError:
                print("Please enter a number, like 40.00.")

        quantity = get_quantity()
        equipment[name] = {
            "price": price,
            "total": quantity,
            "available": quantity
        }
        print("New equipment added.")


# Loads equipment, then repeats the menu until Save and exit.
def main():
    try:
        load_equipment()
    except (OSError, ValueError, KeyError, csv.Error) as error:
        print("Could not load the CSV files:", error)
        print("Keep equipment.csv beside main.py with its original headers.")
        return

    while True:
        show_menu()
        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            view_equipment()
        elif choice == "2":
            add_equipment()
        elif choice in ["3", "4", "5", "6"]:
            print("Coming soon")
        elif choice == "7":
            try:
                save_equipment()
            except OSError as error:
                print("Could not finish saving:", error)
                print("Fix the file problem and choose Save and exit again.")
                continue
            print("Equipment saved. Goodbye!")
            break
        else:
            print("Invalid option. Please choose a number from 1 to 7.")


if __name__ == "__main__":
    main()

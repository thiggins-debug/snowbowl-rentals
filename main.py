# Teddy Higgins
# SnowBowl Montana Rental Shop - Week 2
# These are sample prices and quantities, not actual SnowBowl data.
# Data is only stored while the program is running this week.

import csv
from pathlib import Path
from datetime import datetime

# Find the CSV files beside this script, even from a different working folder.
folder = Path(__file__).parent
equipment = {}
rentals = []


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


def load_rentals():
    rentals.clear()
    with open(folder / "rentals.csv", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            rentals.append({
                "date": row["date"],
                "customer": row["customer"],
                "equipment": row["equipment"],
                "quantity": int(row["quantity"]),
                "days": int(row["days"]),
                "total_cost": float(row["total_cost"])
            })


def save_rentals():
    with open(folder / "rentals.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=[
            "date", "customer", "equipment", "quantity", "days", "total_cost"
        ])
        writer.writeheader()
        writer.writerows(rentals)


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


# Records one rental and reduces the number of available sets.
def record_rental():
    name = input("Equipment name: ").strip().lower().replace(" ", "_")
    if name not in equipment:
        print("That equipment does not exist.")
        return

    customer = input("Customer name: ").strip()
    if customer == "":
        print("Customer name cannot be blank.")
        return

    rental_date = input("Rental date (YYYY-MM-DD): ").strip()
    try:
        parsed_date = datetime.strptime(rental_date, "%Y-%m-%d")
        rental_date = parsed_date.strftime("%Y-%m-%d")
    except ValueError:
        print("Enter a real date using YYYY-MM-DD.")
        return

    try:
        quantity = int(input("Number of sets to rent: "))
        days = int(input("Number of rental days: "))
    except ValueError:
        print("Quantity and days must be whole numbers.")
        return

    if quantity <= 0 or days <= 0:
        print("Quantity and days must be greater than zero.")
        return
    if quantity > equipment[name]["available"]:
        print("Not enough equipment available.")
        return

    total_cost = round(equipment[name]["price"] * quantity * days, 2)
    rental = {
        "date": rental_date,
        "customer": customer,
        "equipment": name,
        "quantity": quantity,
        "days": days,
        "total_cost": total_cost
    }
    rentals.append(rental)
    equipment[name]["available"] -= quantity
    print(f"Rental recorded. Total cost: ${total_cost:.2f}")


def sets_by_equipment():
    counts = dict.fromkeys(equipment, 0)
    for rental in rentals:
        name = rental["equipment"]
        counts[name] = counts.get(name, 0) + rental["quantity"]
    return counts


def view_rental_report():
    print("\n--- Rental Report ---")
    if len(rentals) == 0:
        print("No rentals recorded yet.")
        return
    counts = sets_by_equipment()
    total = sum(rental["total_cost"] for rental in rentals)
    most = max(counts.values())
    leaders = [name for name in counts if counts[name] == most]
    print(f"Rentals recorded: {len(rentals)}")
    print(f"Sets rented: {sum(counts.values())}")
    print(f"Total rental charges: ${total:.2f}")
    print(f"Average charge per rental: ${total / len(rentals):.2f}")
    print(f"Most rented: {', '.join(leaders)} ({most} sets each)")
    print("Sets rented by equipment:")
    for name, count in counts.items():
        print(f"  {name}: {count}")
    print("Rental details:")
    for rental in rentals:
        print(f"{rental['date']} | {rental['customer']} | {rental['equipment']} | "
              f"{rental['quantity']} sets | {rental['days']} days | "
              f"${rental['total_cost']:.2f}")


# Loads both files once, then repeats the menu until Save and exit.
def main():
    try:
        load_equipment()
        load_rentals()
    except (OSError, ValueError, KeyError, csv.Error) as error:
        print("Could not load the CSV files:", error)
        print("Keep equipment.csv and rentals.csv beside main.py with their original headers.")
        return

    while True:
        show_menu()
        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            view_equipment()
        elif choice == "2":
            add_equipment()
        elif choice == "3":
            record_rental()
        elif choice == "5":
            view_rental_report()
        elif choice in ["4", "6"]:
            print("Coming soon")
        elif choice == "7":
            try:
                save_equipment()
                save_rentals()
            except OSError as error:
                print("Could not finish saving:", error)
                print("Fix the file problem and choose Save and exit again.")
                continue
            print("Equipment and rentals saved. Goodbye!")
            break
        else:
            print("Invalid option. Please choose a number from 1 to 7.")


if __name__ == "__main__":
    main()

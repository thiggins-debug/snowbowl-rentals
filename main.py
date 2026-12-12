import csv
import reports
import simulation


# Run the app from the project folder so it can open the two CSV files.
equipment = {}
rentals = []


# Load stock and daily rates from the equipment file.
def load_equipment():
    equipment.clear()
    with open("equipment.csv", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            equipment[row["name"]] = {
                "price": float(row["price"]),
                "total": int(row["total"]),
                "available": int(row["available"])
            }


# Write the current stock and rates to the equipment file.
def save_equipment():
    with open("equipment.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["name", "price", "total", "available"])
        for name, item in equipment.items():
            writer.writerow([name, item["price"], item["total"], item["available"]])


# Read rental records and convert numeric fields for calculations.
def load_rentals():
    rentals.clear()
    with open("rentals.csv", newline="") as file:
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


# Write all rental records using the original column names.
def save_rentals():
    with open("rentals.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=[
            "date", "customer", "equipment", "quantity", "days", "total_cost"
        ])
        writer.writeheader()
        writer.writerows(rentals)


# Prints each equipment type and all of its details.
def view_equipment():
    print("\n--- Equipment ---")
    for name in equipment:
        item = equipment[name]
        print("\nEquipment:", name.replace("_", " ").title())
        print(f"Daily price: ${item['price']:.2f}")
        print("Total quantity:", item["total"])
        print("Available quantity:", item["available"])


# Read a bounded whole number without converting oversized or nonnumeric input.
def read_count(prompt, maximum):
    while True:
        value = input(f"{prompt} (1 to {maximum}): ").strip()
        if len(value) <= len(str(maximum)) and value.isascii() and value.isdigit():
            number = int(value)
            if 1 <= number <= maximum:
                return number
        print(f"Enter a whole number between 1 and {maximum}.")


# Normalize equipment names so spaces, underscores, and capitalization match.
def equipment_name():
    name = input("Equipment type (for example, Adult Ski Set): ").strip().lower()
    return "_".join(name.replace("_", " ").split())


# Check a person's or item's name before storing it in the CSV.
def valid_name(name):
    if len(name) > 60:
        return False
    has_letter = False
    for character in name:
        if character.isalpha():
            has_letter = True
        elif character not in " _-.'’":
            return False
    return has_letter


# Read a daily price in dollars with up to two decimal places.
def read_price():
    while True:
        value = input("Daily price in dollars (0.01 to 500.00): ").strip()
        parts = value.split(".")
        digits = value.replace(".", "", 1)
        if len(value) <= 6 and digits.isascii() and digits.isdigit():
            if len(parts) == 1 or len(parts[1]) <= 2:
                price = float(value)
                if 0 < price <= 500:
                    return price
        print("Enter a price from $0.01 to $500.00, such as 40.00.")


# Add a new type or increase the stock for an existing type.
def add_equipment():
    name = equipment_name()
    if not valid_name(name):
        print("Use a descriptive equipment name of up to 60 letters and spaces.")
        return
    if name in equipment:
        item = equipment[name]
        if item["total"] >= 500:
            print("This type already has the maximum of 500 sets.")
            return
        quantity = read_count("Sets to add", 500 - item["total"])
        item["total"] += quantity
        item["available"] += quantity
    else:
        price = read_price()
        quantity = read_count("Starting stock in sets", 500)
        equipment[name] = {"price": price, "total": quantity, "available": quantity}
    print(f"Added {quantity} sets. Available {name.replace('_', ' ')}: {equipment[name]['available']}.")


# Validate a calendar date by checking its parts against the actual month length.
def read_date(prompt):
    value = input(prompt).strip()
    parts = value.split("-")
    if len(value) == 10 and len(parts) == 3:
        year, month, day = parts
        digits = year + month + day
        if len(year) == 4 and len(month) == 2 and digits.isascii() and digits.isdigit():
            year, month, day = int(year), int(month), int(day)
            if 2000 <= year <= 2100 and 1 <= month <= 12:
                month_lengths = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
                if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0):
                    month_lengths[1] = 29
                if 1 <= day <= month_lengths[month - 1]:
                    return value
    print("Enter a real date from 2000 through 2100, such as 2026-11-21.")
    return ""


# Record a checkout only after the details and stock level have been validated.
def record_rental():
    name = equipment_name()
    if name not in equipment:
        print("Unknown equipment. Choose 1 to see the available types.")
        return
    item = equipment[name]
    if item["available"] == 0:
        print("All sets of this type are checked out.")
        return
    customer = input("Customer's full name: ").strip()
    if not valid_name(customer):
        print("Enter a customer name using letters, spaces, or name punctuation.")
        return
    rental_date = read_date("Rental date (YYYY-MM-DD): ")
    if rental_date == "":
        return
    quantity = read_count("Sets to rent", item["available"])
    days = read_count("Rental length in days", 30)
    charge = round(item["price"] * quantity * days, 2)
    rentals.append({"date": rental_date, "customer": customer, "equipment": name,
                    "quantity": quantity, "days": days, "total_cost": charge})
    item["available"] -= quantity
    print(f"Rental recorded for {customer}. Charge: ${charge:.2f}. Sets remaining: {item['available']}.")


# Save the shop records and show the closing totals for the date entered.
def close_day():
    day = read_date("Date to close (YYYY-MM-DD): ")
    if day == "":
        return
    save_equipment()
    save_rentals()
    reports.closing_summary(day, rentals)
    print("Equipment and rentals saved.")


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
    print("8. Create rental charts")


# Loads both files once, then repeats the menu until Save and exit.
def main():
    load_equipment()
    load_rentals()
    while True:
        show_menu()
        choice = input("Choose an option (1-8): ").strip()

        if choice == "1":
            view_equipment()
        elif choice == "2":
            add_equipment()
        elif choice == "3":
            record_rental()
        elif choice == "5":
            reports.view_rental_report(equipment, rentals)
        elif choice == "6":
            simulation.run_simulation()
        elif choice == "4":
            close_day()
        elif choice == "8":
            reports.charts(equipment, rentals)
        elif choice == "7":
            save_equipment()
            save_rentals()
            print("Equipment and rentals saved. Goodbye!")
            break
        else:
            print("Invalid option. Please choose a number from 1 to 8.")


main()

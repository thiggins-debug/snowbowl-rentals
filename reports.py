import matplotlib.pyplot as plt


# Add the quantity on each rental to the matching equipment total.
def sets_by_equipment(equipment, rentals):
    counts = {}
    for name in equipment:
        counts[name] = 0
    for rental in rentals:
        name = rental["equipment"]
        counts[name] = counts.get(name, 0) + rental["quantity"]
    return counts


# Show rental counts and charges for the selected checkout date.
def closing_summary(day, rentals):
    transactions = 0
    charges = 0
    sets = 0
    for rental in rentals:
        if rental["date"] == day:
            transactions += 1
            charges += rental["total_cost"]
            sets += rental["quantity"]
    print(f"\nClosing summary for {day}\nRentals recorded: {transactions}\nSets checked out: {sets}\nRental charges: ${charges:,.2f}")


# Show total charges, sets by type, and the transactions behind the totals.
def view_rental_report(equipment, rentals):
    print("\nSnowBowl rental report")
    if not rentals:
        print("No rentals recorded yet.")
        return
    counts = sets_by_equipment(equipment, rentals)
    total = 0
    for rental in rentals:
        total += rental["total_cost"]
    print(f"Rentals recorded: {len(rentals)}\nSets rented: {sum(counts.values())}")
    print(f"Total rental charges: ${total:,.2f}\nAverage charge per rental: ${total / len(rentals):,.2f}")
    print("\nSets rented by equipment")
    for name, quantity in counts.items():
        label = name.replace("_", " ").title()
        print(f"{label}: {quantity}")
        if quantity == max(counts.values()):
            print("  Most-rented equipment")
    print("\nRental details")
    for rental in rentals:
        print(f"{rental['date']} | {rental['customer']} | {rental['equipment'].replace('_', ' ')} | "
              f"Sets: {rental['quantity']} | Days: {rental['days']} | ${rental['total_cost']:.2f}")


# Save the equipment mix and pickup trend for the dates in the rental log.
def charts(equipment, rentals):
    if not rentals:
        print("Record a rental before creating charts.")
        return
    daily = {}
    for rental in rentals:
        day = rental["date"]
        daily[day] = daily.get(day, 0) + rental["quantity"]
    days = sorted(daily)
    period = f"{days[0]} to {days[-1]}"
    counts = sets_by_equipment(equipment, rentals)
    labels = []
    for name in counts:
        labels.append(name.replace("_", " ").title())
    plt.figure(figsize=(9, max(4, len(labels) * 0.45)))
    plt.barh(labels, counts.values(), color="#28786e")
    plt.title("Sets rented by equipment type\n" + period)
    plt.xlabel("Sets rented (sets)")
    plt.ylabel("Equipment type")
    plt.tight_layout()
    plt.savefig("sets_by_equipment.png")
    plt.close()
    quantities = []
    for day in days:
        quantities.append(daily[day])
    plt.figure(figsize=(9, 4.5))
    plt.plot(days, quantities, marker="o", color="#24658b")
    plt.title("Sets checked out on recorded rental dates\n" + period)
    plt.xlabel("Checkout date")
    plt.ylabel("Sets checked out (sets)")
    plt.ylim(bottom=0)
    step = max(1, (len(days) + 6) // 7)
    plt.xticks(days[::step], rotation=25, ha="right")
    plt.tight_layout()
    plt.savefig("sets_by_day.png")
    plt.close()
    print("Saved sets_by_equipment.png and sets_by_day.png in the project folder.")

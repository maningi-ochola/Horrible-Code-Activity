# Tip Calculator - demonstrates KISS, DRY, and Single Responsibility.

def get_bill_amount():
    """Ask the user for the restaurant bill and return it."""
    return float(input("Enter the bill amount: $"))


def get_tip_percentage():
    """Ask the user for a tip percentage and return it."""
    return float(input("Enter the tip percentage (for example, 18): "))


def get_number_of_people():
    """Ask how many people are splitting the bill."""
    return int(input("How many people are splitting the bill? "))


def calculate_tip(bill, tip_percentage):
    """Calculate and return the tip amount."""
    return bill * (tip_percentage / 100)


def calculate_total(bill, tip):
    """Add the bill and tip, then return the total."""
    return bill + tip


def split_total(total, number_of_people):
    """Calculate each person's share of the total."""
    return total / number_of_people


def display_receipt(bill, tip, total, per_person):
    """Display the completed bill summary."""
    print("\n--- BILL SUMMARY ---")
    print(f"Bill: ${bill:.2f}")
    print(f"Tip: ${tip:.2f}")
    print(f"Total: ${total:.2f}")
    print(f"Each person pays: ${per_person:.2f}")


def main():
    """Coordinate the program by calling the smaller functions."""
    bill = get_bill_amount()
    tip_percentage = get_tip_percentage()
    number_of_people = get_number_of_people()

    tip = calculate_tip(bill, tip_percentage)
    total = calculate_total(bill, tip)
    per_person = split_total(total, number_of_people)

    display_receipt(bill, tip, total, per_person)


if __name__ == "__main__":
    main()

# Tip Calculator - intentionally poor coding practices

def do_everything():
    print("WELCOME TO THE TIP CALCULATOR")
    bill = float(input("Enter the bill amount: $"))
    people = int(input("How many people are splitting the bill? "))
    tip_choice = input("Enter tip percentage (15, 18, or 20): ")

    # Complicated conditional logic makes a simple choice harder to follow.
    if tip_choice == "15":
        tip = bill * 0.15
    elif tip_choice == "18":
        tip = bill * 0.18
    elif tip_choice == "20":
        tip = bill * 0.20
    else:
        tip = bill * 0.18

    # The total calculation is repeated unnecessarily.
    total = bill + (bill * (float(tip_choice) / 100) if tip_choice in ["15", "18", "20"] else bill * 0.18)
    print("Bill: $", round(bill, 2))
    print("Tip: $", round(tip, 2))
    print("Total: $", round(total, 2))
    print("Each person pays: $", round(total / people, 2))


def calculate_again(amount, percentage):
    # Repeats calculations instead of reusing existing results.
    tip_amount = amount * (percentage / 100)
    grand_total = amount + (amount * (percentage / 100))
    print("The tip is $", round(tip_amount, 2))
    print("The total is $", round(grand_total, 2))
    return grand_total


def print_receipt():
    # Mixes input, calculations, and output in one function.
    amount = float(input("Enter the bill again for the receipt: $"))
    percentage = float(input("Enter the tip percentage again: "))
    tip_amount = amount * percentage / 100
    total_amount = amount + amount * percentage / 100
    print("RECEIPT")
    print("Original bill: $", round(amount, 2))
    print("Tip amount: $", round(tip_amount, 2))
    print("Final amount: $", round(total_amount, 2))


if __name__ == "__main__":
    do_everything()

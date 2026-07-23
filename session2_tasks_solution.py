# ============================================================
# Software Fundamentals - Session 2
# Three challenges without lists or dictionaries
# ============================================================


# ------------------------------------------------------------
# Challenge 1: The Cash Dispenser
# ------------------------------------------------------------

def count_notes(amount, note_value):
    return amount // note_value


def cash_dispenser():
    print("\n--- Challenge 1: The Cash Dispenser ---")

    amount = int(input("Enter the amount you want to withdraw: "))

    if amount <= 0:
        print("❌ Enter an amount greater than 0 EGP.")

    elif amount % 50 != 0:
        print("❌ The machine only dispenses multiples of 50 EGP.")

    elif amount > 10000:
        print("❌ Daily limit is 10000 EGP.")

    else:
        remaining = amount
        total_notes = 0

        # Calculate 500 EGP notes
        notes_500 = count_notes(remaining, 500)
        remaining = remaining % 500
        total_notes = total_notes + notes_500

        # Calculate 200 EGP notes
        notes_200 = count_notes(remaining, 200)
        remaining = remaining % 200
        total_notes = total_notes + notes_200

        # Calculate 100 EGP notes
        notes_100 = count_notes(remaining, 100)
        remaining = remaining % 100
        total_notes = total_notes + notes_100

        # Calculate 50 EGP notes
        notes_50 = count_notes(remaining, 50)
        remaining = remaining % 50
        total_notes = total_notes + notes_50

        print(f"\nWithdrawing {amount} EGP:")

        # Print only notes that are used
        if notes_500 > 0:
            print(f"500 x {notes_500}")

        if notes_200 > 0:
            print(f"200 x {notes_200}")

        if notes_100 > 0:
            print(f"100 x {notes_100}")

        if notes_50 > 0:
            print(f"50 x {notes_50}")

        print(f"Total notes: {total_notes}")


# ------------------------------------------------------------
# Challenge 2: The Savings Goal
# ------------------------------------------------------------

def grow(balance, monthly_deposit):
    # First, add the monthly deposit
    balance = balance + monthly_deposit

    # Then, add 1.2% interest
    balance = balance + (balance * 1.2 / 100)

    return balance


def savings_goal():
    print("\n--- Challenge 2: The Savings Goal ---")

    opening_balance = float(input("Enter the opening balance: "))
    monthly_deposit = float(input("Enter the monthly deposit: "))
    goal = float(input("Enter the savings goal: "))

    balance = opening_balance
    months = 0

    # Includes the opening balance and all monthly deposits
    total_deposited = opening_balance

    while balance < goal and months < 120:
        balance = grow(balance, monthly_deposit)

        months = months + 1
        total_deposited = total_deposited + monthly_deposit

        print(f"Month {months:2}: {balance:.2f} EGP")

    if balance >= goal:
        pure_interest = balance - total_deposited

        print("\n✅ Goal reached!")
        print(f"Months needed: {months}")
        print(f"Total deposited: {total_deposited:.2f} EGP")
        print(f"Pure interest: {pure_interest:.2f} EGP")
        print(f"Final balance: {balance:.2f} EGP")

    else:
        print("\n❌ Goal not reachable in 10 years.")


# ------------------------------------------------------------
# Challenge 3: Is This Card Real?
# ------------------------------------------------------------

def calculate_luhn_total(card_number):
    total = 0
    position = 1
    number = card_number

    # Read the digits from right to left
    while number > 0:
        # Get the final digit
        digit = number % 10

        # Double every second digit from the right
        if position % 2 == 0:
            digit = digit * 2

            # Subtract 9 if the doubled digit is greater than 9
            if digit > 9:
                digit = digit - 9

        total = total + digit

        # Remove the final digit
        number = number // 10

        position = position + 1

    return total


def is_valid_card(card_number):
    return (
        card_number > 0
        and calculate_luhn_total(card_number) % 10 == 0
    )


def card_checker():
    print("\n--- Challenge 3: Is This Card Real? ---")

    card_number = int(input("Enter the card number: "))

    if is_valid_card(card_number):
        print("✅ VALID card number")
    else:
        print("❌ INVALID card number")


# ------------------------------------------------------------
# Main Program
# ------------------------------------------------------------

def main():
    print("Software Fundamentals - Session 2")
    print("1. The Cash Dispenser")
    print("2. The Savings Goal")
    print("3. Is This Card Real?")
    print("4. Run all challenges")

    choice = int(input("Choose 1, 2, 3, or 4: "))

    if choice == 1:
        cash_dispenser()

    elif choice == 2:
        savings_goal()

    elif choice == 3:
        card_checker()

    elif choice == 4:
        cash_dispenser()
        savings_goal()
        card_checker()

    else:
        print("❌ Invalid choice.")


main()
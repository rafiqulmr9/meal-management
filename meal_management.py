
import datetime


# 1. Members Data (Nested Dictionary)


members = {
    "Rafi": {"meals": 0, "deposit": 0},
    "Niloy": {"meals": 0, "deposit": 0},
    "Sakib": {"meals": 0, "deposit": 0},
}

# Bazar Data (List of Tuples)
bazar_list = []



# 2. Input Validation Function


def get_positive_number(message):
    while True:
        try:
            number = float(input(message))

            if number <= 0:
                print("0 Or, negative numbers are not acceptable!")
                continue

            return number

        except ValueError:
            print("Please enter a valid number!")



# 3. Add Meal Function


def add_meal():
    name = input("Member's name: ").strip()

    if name not in members:
        print("No such member found.")
        return

    meals = get_positive_number("How many meals to add: ")

    members[name]["meals"] += meals

    print(f"Meals added for {name}: {meals}")



# 4. Add Deposit Function


def add_deposit():
    name = input("Member's name: ").strip()

    if name not in members:
        print("No such member found.")
        return

    amount = get_positive_number("How much money to deposit: ")

    members[name]["deposit"] += amount

    print(f"Deposit added for {name}: ${amount:.2f}")



# 5. Add Bazar Function


def add_bazar():
    name = input("Member's name: ").strip()

    if name not in members:
        print("No such member found.")
        return

    amount = get_positive_number("Bazar expense: ")

    today = datetime.date.today().strftime("%d %b")

    bazar_list.append((today, name, amount))

    print(f"{name}'s bazar expense added: ${amount:.2f}")



# 6. Meal Rate Function


def meal_rate():

    total_meals = sum(
        member["meals"] for member in members.values()
    )

    total_bazar = sum(
        item[2] for item in bazar_list
    )

    if total_meals == 0:
        return 0

    return total_bazar / total_meals



# 7. Monthly Report Function


def report():

    print("\n" + "=" * 45)
    print("          MESS MONTHLY REPORT")
    print("=" * 45)

    today = datetime.date.today()

    print("Report Date:", today.strftime("%d %B %Y"))

    total_meals = sum(
        member["meals"] for member in members.values()
    )

    total_deposit = sum(
        member["deposit"] for member in members.values()
    )

    total_bazar = sum(
        item[2] for item in bazar_list
    )

    if total_meals == 0:
        print("\nNo meals added yet.")
        return

    rate = meal_rate()

    print(f"\nTotal Meals    : {total_meals:g}")
    print(f"Total Bazar    : TK{total_bazar:.2f}")
    print(f"Total Deposit  : TK{total_deposit:.2f}")
    print(f"Meal Rate      : TK{rate:.2f}")

    print("\n" + "-" * 45)
    print("          MEMBER DETAILS")
    print("-" * 45)

    for name, data in members.items():

        meals = data["meals"]
        deposit = data["deposit"]

        cost = meals * rate

        balance = deposit - cost

        print(f"\nName       : {name}")
        print(f"Meals      : {meals:g}")
        print(f"Deposit    : TK{deposit:.2f}")
        print(f"Meal Cost  : TK{cost:.2f}")

        if balance > 0:
            print(f"Refund     : TK{balance:.2f}")
            print("Status     : Money to be refunded")

        elif balance < 0:
            print(f"Due        : TK{abs(balance):.2f}")
            print("Status     : Money to be paid")

        else:
            print("Balance    : TK0.00")
            print("Status     : Account Balanced")

    print("\n" + "=" * 45)
    print("             REPORT END")
    print("=" * 45)



# 8. Main Menu


while True:

    print("\n========== MESS MANAGEMENT ==========")

    print("1. Add Meal")
    print("2. Add Deposit")
    print("3. Add Bazar")
    print("4. Monthly Report")
    print("5. Exit")

    choice = input("\nSelect an option: ").strip()

    if choice == "1":
        add_meal()

    elif choice == "2":
        add_deposit()

    elif choice == "3":
        add_bazar()

    elif choice == "4":
        report()

    elif choice == "5":
        print("Mess Management System is closing.")
        break

    else:
        print("Invalid option! Please try again.")

import json
import csv

def show_menu():
    print()
    print("=== Personal Expense Tracker ===")
    print()
    print("1. Add expense")
    print("2. Show all expenses")
    print("3. Show total expenses")
    print("4. Show expenses by category")
    print("5. Export expenses to expenses.csv")
    print("0. Exit")
    print()


def load_expenses():
    with open("expenses.json", "r", encoding="UTF-8") as file:
        return json.load(file)


def export_expenses_csv(expenses_list: list):
    try:
        with open("expenses.csv", "w", encoding="UTF-8", newline="") as file:
            writer = csv.DictWriter(file, ["name", "category", "amount"], extrasaction="ignore")
            writer.writeheader()
            writer.writerows(expenses_list)
        print("Export successful")
    except OSError:
        print("Error: file operation has failed")
        

def validate_data(expenses_list: list):
    if isinstance(expenses_list, list):
        for expense in expenses_list:
            if (not isinstance(expense, dict) or 
                not (expense.get("name") and 
                isinstance(expense["name"], str) and
                expense["name"].strip())):
                return False
            if not (expense.get("category") and
                    isinstance(expense["category"], str) and
                    expense["category"].strip()):
                return False
            if (not expense.get("amount") or
                not isinstance(expense["amount"], (float, int)) or
                expense["amount"] <= 0 or
                isinstance(expense["amount"], bool)):
                return False
    else:
        return False
    return True


def save_expenses_json(expenses_list: list):
    try:
        with open("expenses.json", "w", encoding="UTF-8") as file:
            json.dump(expenses_list, file, indent=4, ensure_ascii=False)
    except OSError:
        print("Error: file operation failed. Changes were not saved.")
        expenses_list.pop()


def add_expense():
    while True:
        expense_name = input("Enter expense's name: ").strip()
        if not expense_name:
            print("Error: expense's name cannot be empty")
        else:
            break
    while True:
        category = input("Enter the category of expense: ").strip()
        if not category:
            print("Error: category cannot be empty")
        else:
            break
    while True:
        try:
            expense_pln = float(input("Enter your expense amount in PLN: "))
            if expense_pln <= 0:
                print("Error: expense must be more than zero")
            else:
                break
        except ValueError:
            print("Error: please provide a valid expense amount")
    return {
        "name": expense_name,
        "category": category,
        "amount": expense_pln
    }


def show_expenses(expenses):
    if expenses:
        for expense in expenses:
            print(f"{expense["name"]}\t{expense["category"]}\t{expense["amount"]:.2f} PLN")
    else:
        print("There are no expenses yet")


def show_total(expenses):
    if expenses:
        total = 0.0
        for expense in expenses:
            total += expense["amount"]
        return f"Total expenses: {total:.2f} PLN"
    else:
        return "There are no expenses yet"


def show_filtered_expenses(expenses):
    while True:
        category = input("Enter a category: ").strip().lower()
        if category:
            break
        else:
            print("Error: category cannot be empty")
    filtered_expense_list = []
    if expenses:
        for expense in expenses:
            if expense["category"].lower() == category:
                filtered_expense_list.append(expense)
        if filtered_expense_list:
            print(f"{show_total(filtered_expense_list)} in {category}")
        else:
            print(f"0.00 PLN in {category}")
    else:
        print("There are no expenses yet")



def main():
    try:    
        expenses_list = load_expenses()
    except FileNotFoundError:
        expenses_list = []
    except json.JSONDecodeError:
        print("Error: input file is broken")
        exit()
    except UnicodeError:
        print("Error: input file encoding is broken")
        exit()
    except OSError:
        print("Error: file operation has failed")
        exit()
    if not validate_data(expenses_list):
        print("Error: not valid data in the input file")
        exit()
    while True:
        show_menu()
        selected_option = input("Select an option: ")
        if selected_option == "1":
            expenses_list.append(add_expense())
            save_expenses_json(expenses_list)
        elif selected_option == "2":
            show_expenses(expenses_list)
        elif selected_option == "3":
            print(show_total(expenses_list))
        elif selected_option == "4":
            show_filtered_expenses(expenses_list)
        elif selected_option == "5":
            export_expenses_csv(expenses_list)
        elif selected_option == "0":
            print("Exiting...")
            break
        else:
            print("Error: incorrect option")


main()
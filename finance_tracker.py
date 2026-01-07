import json
import os

def load_data():
    if os.path.exists('data.json'):
        with open('data.json', 'r') as file:
            return json.load(file)
    return {"income": [], "expenses": []}

def save_data(data):
    with open('data.json', 'w') as file:
        json.dump(data, file, indent=4)

def add_income(data):
    try:
        amount = float(input("Enter Income Amount: "))
        category = input("Enter Income Source: ")
        data['income'].append({"amount": amount, "category": category})
        save_data(data)
        print("Successfully added income!")
    except ValueError:
        print("Error: Please enter a valid number for amount.")

def add_expense(data):
    try:
        amount = float(input("Enter Expense Amount: "))
        category = input("Enter Expense Category: ")
        data['expenses'].append({"amount": amount, "category": category})
        save_data(data)
        print("Successfully added expense!")
    except ValueError:
        print("Error: Please enter a valid number for amount.")

def show_report(data):
    print("\n--- Financial Report ---")
    
    print("\n--- Income ---")
    total_income = 0
    if not data['income']:
        print("No income recorded yet.")
    else:
        for item in data['income']:
            print(f"- Category: {item['category']}, Amount: {item['amount']}")
            total_income += item['amount']
    print(f"Total Income: {total_income}")

    print("\n--- Expenses ---")
    total_expense = 0
    if not data['expenses']:
        print("No expenses recorded yet.")
    else:
        for item in data['expenses']:
            print(f"- Category: {item['category']}, Amount: {item['amount']}")
            total_expense += item['amount']
    print(f"Total Expense: {total_expense}")

    print("\n--- Balance ---")
    balance = total_income - total_expense
    print(f"Final Balance: {balance}")


def main():
    data = load_data()
    while True:
        print("\n1. Add Income\n2. Add Expense\n3. Show Report\n4. Exit")
        choice = input("Select an option: ")
        
        if choice == '1':
            add_income(data)
        elif choice == '2':
            add_expense(data)
        elif choice == '3':
            show_report(data)
        elif choice == '4':
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
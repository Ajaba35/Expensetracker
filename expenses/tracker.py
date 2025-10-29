import json
import os
from datetime import datetime

def add_expense(expenses, amount, category, description, date):
    new_id = len(expenses) + 1

    expense = {
        "id": new_id,
        "amount": amount,
        "category": category,
        "description": description,
        "date": date
    }

    expenses.append(expense)
    return expense


def list_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\n--- All Expenses ---")
    for exp in expenses:
        print(f"#{exp['id']}: €{exp['amount']} - {exp['category']} ({exp['description']}) on {exp['date']}")




def summary_by_category(expenses):
    if not expenses:
        print("No expenses to summarize.")
        return

    summary = {}

    for exp in expenses:
        category = exp["category"]
        amount = exp["amount"]

        if category in summary:
            summary[category] += amount
        else:
            summary[category] = amount

    print("\n--- Spending by Category ---")
    for cat, total in summary.items():
        print(f"{cat}: €{total:.2f}")

    return summary


def filter_expenses_by_date(expenses, start_date=None, end_date=None):
    filtered = []

    start = datetime.strptime(start_date, "%Y-%m-%d") if start_date else None
    end = datetime.strptime(end_date, "%Y-%m-%d") if end_date else None

    for exp in expenses:
        exp_date = datetime.strptime(exp["date"], "%Y-%m-%d")

        if start and exp_date < start:
            continue
        if end and exp_date > end:
            continue

        filtered.append(exp)

    return filtered




def save_expenses(expenses, filename="expenses.json"):
    with open(filename, "w") as f:
        json.dump(expenses, f, indent=4)
    print("💾 Expenses saved successfully.")


def load_expenses(filename="expenses.json"):
    if os.path.exists(filename):
        with open(filename, "r") as f:
            return json.load(f)
    return []
# ─────────────────────────────────────────────
#  Personal Expense Tracker
#  Author: Abhinandana A Poojary
# ─────────────────────────────────────────────

import json
import os
from datetime import datetime, date
from collections import defaultdict

DATA_FILE = "expenses.json"
CATEGORIES = ["Food", "Transport", "Shopping", "Entertainment", "Health", "Education", "Other"]


# ── Data Layer ────────────────────────────────
def load_expenses():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []


def save_expenses(expenses):
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=2)


# ── Core Functions ────────────────────────────
def add_expense(expenses):
    print("\n--- Add Expense ---")
    try:
        amount = float(input("Amount (₹): "))
    except ValueError:
        print("Invalid amount."); return

    print("Categories:")
    for i, cat in enumerate(CATEGORIES, 1):
        print(f"  {i}. {cat}")
    try:
        cat_idx = int(input("Choose category (1-7): ")) - 1
        category = CATEGORIES[cat_idx]
    except (ValueError, IndexError):
        print("Invalid category."); return

    description = input("Description (optional): ").strip() or "—"
    date_input  = input("Date (YYYY-MM-DD) or press Enter for today: ").strip()
    exp_date    = date_input if date_input else str(date.today())

    expense = {
        "id":          len(expenses) + 1,
        "amount":      amount,
        "category":    category,
        "description": description,
        "date":        exp_date
    }
    expenses.append(expense)
    save_expenses(expenses)
    print(f"✓ Expense of ₹{amount:.2f} added under '{category}'.")


def view_expenses(expenses):
    if not expenses:
        print("\nNo expenses recorded yet."); return
    print(f"\n{'ID':<5} {'Date':<12} {'Category':<15} {'Amount':>10}  Description")
    print("─" * 60)
    for e in expenses:
        print(f"{e['id']:<5} {e['date']:<12} {e['category']:<15} ₹{e['amount']:>8.2f}  {e['description']}")
    print("─" * 60)
    total = sum(e["amount"] for e in expenses)
    print(f"{'Total':<33} ₹{total:>8.2f}")


def delete_expense(expenses):
    view_expenses(expenses)
    try:
        eid = int(input("\nEnter ID to delete: "))
        for i, e in enumerate(expenses):
            if e["id"] == eid:
                expenses.pop(i)
                save_expenses(expenses)
                print("Expense deleted."); return
        print("ID not found.")
    except ValueError:
        print("Invalid input.")


def category_summary(expenses):
    if not expenses:
        print("\nNo expenses to summarise."); return
    totals = defaultdict(float)
    for e in expenses:
        totals[e["category"]] += e["amount"]
    grand = sum(totals.values())
    print("\n--- Spending by Category ---")
    print(f"{'Category':<18} {'Amount':>10}  {'%':>6}")
    print("─" * 38)
    for cat, amt in sorted(totals.items(), key=lambda x: -x[1]):
        pct = (amt / grand * 100) if grand else 0
        print(f"{cat:<18} ₹{amt:>8.2f}  {pct:>5.1f}%")
    print("─" * 38)
    print(f"{'Total':<18} ₹{grand:>8.2f}")


def weekly_report(expenses):
    if not expenses:
        print("\nNo expenses recorded."); return
    weeks = defaultdict(float)
    for e in expenses:
        d    = datetime.strptime(e["date"], "%Y-%m-%d")
        week = d.strftime("Week %W, %Y")
        weeks[week] += e["amount"]
    print("\n--- Weekly Report ---")
    for week, total in sorted(weeks.items()):
        print(f"  {week}: ₹{total:.2f}")


def monthly_report(expenses):
    if not expenses:
        print("\nNo expenses recorded."); return
    months = defaultdict(float)
    for e in expenses:
        d     = datetime.strptime(e["date"], "%Y-%m-%d")
        month = d.strftime("%B %Y")
        months[month] += e["amount"]
    print("\n--- Monthly Report ---")
    for month, total in sorted(months.items()):
        print(f"  {month}: ₹{total:.2f}")


def filter_by_category(expenses):
    print("\nCategories:")
    for i, cat in enumerate(CATEGORIES, 1):
        print(f"  {i}. {cat}")
    try:
        cat_idx  = int(input("Choose category: ")) - 1
        category = CATEGORIES[cat_idx]
    except (ValueError, IndexError):
        print("Invalid."); return
    filtered = [e for e in expenses if e["category"] == category]
    print(f"\nExpenses in '{category}':")
    view_expenses(filtered)


# ── Main Menu ─────────────────────────────────
def main():
    expenses = load_expenses()
    print("=" * 40)
    print("    Personal Expense Tracker")
    print("=" * 40)

    menu = {
        "1": ("Add expense",            lambda: add_expense(expenses)),
        "2": ("View all expenses",      lambda: view_expenses(expenses)),
        "3": ("Delete an expense",      lambda: delete_expense(expenses)),
        "4": ("Category summary",       lambda: category_summary(expenses)),
        "5": ("Weekly report",          lambda: weekly_report(expenses)),
        "6": ("Monthly report",         lambda: monthly_report(expenses)),
        "7": ("Filter by category",     lambda: filter_by_category(expenses)),
        "8": ("Exit",                   None),
    }

    while True:
        print("\n--- MENU ---")
        for key, (label, _) in menu.items():
            print(f"  {key}. {label}")
        choice = input("Choose: ").strip()

        if choice == "8":
            print("Goodbye!"); break
        elif choice in menu:
            menu[choice][1]()
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()

from src.expense import Expense
from src import file_manager, reports
from src.utils import validate_amount, validate_date, pause
import os
from pathlib import Path

CATEGORIES = ["Food", "Transport", "Entertainment", "Shopping", "Bills", "Other"]

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    print("="*40)
    print("     PERSONAL FINANCE MANAGER")
    print("="*40)

def add_expense(expenses):
    print("\nADD NEW EXPENSE:")
    try:
        amount = validate_amount(input("Enter amount: ").strip())
        print("Choose category or type new:")
        for i, c in enumerate(CATEGORIES, start=1):
            print(f"{i}. {c}")
        cat = input("Enter category (name or number): ").strip()
        if cat.isdigit():
            idx = int(cat)-1
            category = CATEGORIES[idx] if 0 <= idx < len(CATEGORIES) else "Other"
        else:
            category = cat or "Other"
        date = validate_date(input("Enter date (YYYY-MM-DD): ").strip())
        desc = input("Enter description: ").strip()
        exp = Expense(amount=amount, category=category, date=date, description=desc)
        expenses.append(exp)
        file_manager.save_expenses(expenses)
        print("\n✅ Expense added successfully!")
    except Exception as e:
        print(f"Error: {e}")
    pause()

def view_all(expenses):
    print("\nALL EXPENSES:")
    if not expenses:
        print("No expenses found.")
    else:
        for i, e in enumerate(expenses, start=1):
            print(f"{i}. {e}")
    pause()

def view_category_summary(expenses):
    print("\nCATEGORY-WISE SUMMARY:")
    summary = reports.category_summary(expenses)
    if not summary:
        print("No data.")
    else:
        for cat, amt in summary.items():
            print(f"{cat}: ₹{amt:.2f}")
    pause()

def generate_monthly_report(expenses):
    print("\nMONTHLY SUMMARY:")
    months = reports.monthly_summary(expenses)
    if not months:
        print("No data.")
    else:
        for m, amt in sorted(months.items()):
            print(f"{m}: ₹{amt:.2f}")
    pause()

def search_expenses(expenses):
    q = input("Search by text in description or category: ").strip().lower()
    found = [e for e in expenses if q in e.description.lower() or q in e.category.lower()]
    print(f"\nFound {len(found)} results:")
    for e in found:
        print(e)
    pause()

def backup_data(expenses):
    path = file_manager.backup_data()
    print(f"Backup created at: {path}")
    pause()

def restore_data(expenses):
    backup_dir = Path('data/backups')
    if not backup_dir.exists():
        print("No backups found.")
        pause()
        return
    files = sorted(list(backup_dir.iterdir()), reverse=True)
    for i, f in enumerate(files, start=1):
        print(f"{i}. {f.name}")
    choice = input("Choose file number to restore (or blank to cancel): ").strip()
    if not choice:
        return
    try:
        idx = int(choice)-1
        file_manager.restore_data(files[idx])
        # reload expenses
        new = file_manager.load_expenses()
        expenses.clear()
        expenses.extend(new)
        print("Restore complete.")
    except Exception as e:
        print(f"Error: {e}")
    pause()

def main_menu():
    expenses = file_manager.load_expenses()
    while True:
        clear_screen()
        print_header()
        print("\nMAIN MENU:")
        print("1. Add New Expense")
        print("2. View All Expenses")
        print("3. View Category-wise Summary")
        print("4. Generate Monthly Report")
        print("5. Search Expenses")
        print("6. Backup Data")
        print("7. Restore Data")
        print("8. Exit")
        choice = input("\nEnter your choice (1-8): ").strip()
        if choice == '1':
            add_expense(expenses)
        elif choice == '2':
            view_all(expenses)
        elif choice == '3':
            view_category_summary(expenses)
        elif choice == '4':
            generate_monthly_report(expenses)
        elif choice == '5':
            search_expenses(expenses)
        elif choice == '6':
            backup_data(expenses)
        elif choice == '7':
            restore_data(expenses)
        elif choice == '8':
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")
            pause()

import csv
from pathlib import Path
from src.expense import Expense

DEFAULT_FILE = Path("data/expenses.csv")

def ensure_data_file(path=DEFAULT_FILE):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        with open(path, "w", newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Date', 'Category', 'Amount', 'Description'])

def load_expenses(path=DEFAULT_FILE):
    ensure_data_file(path)
    expenses = []
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.reader(f)
        header = next(reader, None)
        for row in reader:
            if not row or len(row) < 4:
                continue
            expenses.append(Expense.from_row(row))
    return expenses

def save_expenses(expenses, path=DEFAULT_FILE):
    ensure_data_file(path)
    with open(path, "w", newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Date', 'Category', 'Amount', 'Description'])
        for exp in expenses:
            writer.writerow(exp.to_row())

def backup_data(path=DEFAULT_FILE, backup_dir=Path("data/backups")):
    backup_dir.mkdir(parents=True, exist_ok=True)
    import shutil, datetime
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    dest = backup_dir / f"expenses_backup_{timestamp}.csv"
    shutil.copy2(path, dest)
    return dest

def restore_data(backup_file, path=DEFAULT_FILE):
    import shutil
    shutil.copy2(backup_file, path)

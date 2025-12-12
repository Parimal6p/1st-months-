# User Guide - Personal Finance Manager

## Running the application
1. Create and activate a virtual environment.
2. Install dependencies: `pip install -r requirements.txt`
3. Run the program: `python main.py`

## How to use
- Choose `Add New Expense` to add an expense.
- Choose `View All Expenses` to list saved expenses.
- Use `Backup Data` to create a backup copy in `data/backups/`.
- Use `Restore Data` to restore from a backup CSV.

## Extending the project
- Replace CSV with SQLite for better persistence.
- Add a GUI using Tkinter or a web UI using Flask/Streamlit.
- Add charts using matplotlib (optional).

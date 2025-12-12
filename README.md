# Personal Finance Manager (Python CLI)

**Description**
A beginner-friendly Personal Finance Manager implemented in Python.
Tracks expenses, saves to CSV, generates simple reports, and provides backup/restore.

**Requirements**
- Python 3.8+
- Optional: matplotlib (for charts)

**Install**
```bash
python -m venv venv
source venv/bin/activate      # macOS / Linux
venv\Scripts\activate       # Windows
pip install -r requirements.txt
```

**Run**
```bash
python main.py
```

**Project Structure**
```
personal_finance_manager/
├── main.py
├── requirements.txt
├── src/
│   ├── expense.py
│   ├── file_manager.py
│   ├── menu.py
│   ├── reports.py
│   └── utils.py
├── data/
│   └── expenses.csv
├── reports/
├── docs/
│   └── user_guide.md
└── tests/
    └── test_expense.py
```

**Notes**
- This project uses simple CSV persistence.
- The design is modular so you can extend it (databases, GUI, web backends).

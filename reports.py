from collections import defaultdict
from datetime import datetime
from src.expense import Expense
import math

def total_expenses(expenses):
    return sum(e.amount for e in expenses)

def average_expense(expenses):
    if not expenses:
        return 0.0
    return total_expenses(expenses) / len(expenses)

def category_summary(expenses):
    summary = defaultdict(float)
    for e in expenses:
        summary[e.category] += e.amount
    return dict(summary)

def monthly_summary(expenses):
    # returns { 'YYYY-MM': total }
    months = defaultdict(float)
    for e in expenses:
        try:
            key = e.date[:7]  # YYYY-MM
            months[key] += e.amount
        except Exception:
            continue
    return dict(months)

def top_categories(expenses, n=5):
    summary = category_summary(expenses)
    return sorted(summary.items(), key=lambda kv: kv[1], reverse=True)[:n]

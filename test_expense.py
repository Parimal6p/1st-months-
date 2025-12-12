import pytest
from src.expense import Expense

def test_expense_creation():
    e = Expense(amount=100, category='Food', date='2025-01-01', description='Test')
    assert e.amount == 100.0
    assert e.category == 'Food'
    assert e.date == '2025-01-01'

import pytest

def test_invalid_amount():
    with pytest.raises(ValueError):
        Expense(amount='abc', category='Misc', date='2025-01-01')

def test_invalid_date():
    with pytest.raises(ValueError):
        Expense(amount=10, category='Misc', date='01-01-2025')

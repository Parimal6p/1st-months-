from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class Expense:
    amount: float
    category: str
    date: str
    description: str = field(default="")

    def __post_init__(self):
        # Basic validation
        try:
            self.amount = float(self.amount)
        except ValueError:
            raise ValueError("Amount must be a number.")
        # Ensure date is YYYY-MM-DD
        try:
            datetime.strptime(self.date, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Date must be in YYYY-MM-DD format.")

    def to_row(self):
        return [self.date, self.category, f"{self.amount:.2f}", self.description]

    @staticmethod
    def from_row(row):
        # row: [date, category, amount, description]
        date, category, amount, description = row
        return Expense(amount=float(amount), category=category, date=date, description=description)

    def __str__(self):
        return f"{self.date} | {self.category}: ₹{self.amount:.2f} - {self.description}"

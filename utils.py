from datetime import datetime

def validate_amount(value):
    try:
        val = float(value)
        if val < 0:
            raise ValueError("Amount cannot be negative.")
        return val
    except ValueError:
        raise ValueError("Enter a valid numeric amount.")

def validate_date(text):
    try:
        datetime.strptime(text, "%Y-%m-%d")
        return text
    except ValueError:
        raise ValueError("Date must be in YYYY-MM-DD format.")

def pause():
    input('\nPress Enter to continue...') 

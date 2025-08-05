from datetime import datetime

birth_input = input("Enter your birth date (YYYY-MM-DD): ")

try:
    birth_date = datetime.strptime(birth_input, "%Y-%m-%d")
    today = datetime.now()

    age_years = today.year - birth_date.year
    age_months = today.month - birth_date.month
    age_days = today.day - birth_date.day

    if age_days < 0:
        age_months -= 1
        age_days += 30  # rough estimate

    if age_months < 0:
        age_years -= 1
        age_months += 12

    print(f"You are {age_years} years, {age_months} months and {age_days} days old.")
except ValueError:
    print("Invalid format. Use YYYY-MM-DD.")

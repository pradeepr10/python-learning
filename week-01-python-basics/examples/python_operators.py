# Arithmetic, comparison, logical operators, and truthiness
monthly_salary = 75_000
annual_salary = monthly_salary * 12
print(f"Annual salary: {annual_salary:,}")
print(f"Monthly remainder after division by 2: {monthly_salary % 2}")

transaction_amount = 25_000
account_balance = 30_000
account_active = True
can_process = account_active and 0 < transaction_amount <= account_balance
print(f"Can process transaction: {can_process}")

# Truthiness: empty values and zero are false; a non-empty name is true.
customer_name = "Pradeep"
records = []
print(bool(customer_name))  # True
print(bool(records))        # False

# Use equality for values and identity for None checks.
status = "pending"
manager = None
print(status == "pending")
print(manager is None)
print("TXN" in "TXN123")

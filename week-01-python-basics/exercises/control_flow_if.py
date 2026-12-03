transaction_amount = 25_000
account_balance = 30_000

# Task 1 and 2: report whether the transaction amount is valid.
if transaction_amount > 0:
    print("Valid transaction")
else:
    print("Invalid transaction")

# Task 3: compare the transaction amount with the available balance.
if transaction_amount <= account_balance:
    print("Sufficient balance")
else:
    print("Insufficient balance")

# Task 4: check the highest threshold first so categories do not overlap.
if transaction_amount >= 50_000:
    print("High-value transaction")
elif transaction_amount >= 10_000:
    print("Medium-value transaction")
elif transaction_amount >= 1:
    print("Low-value transaction")
else:
    print("Invalid transaction")

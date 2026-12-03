# Conditions and mutually exclusive transaction categories.
transaction_amount = 25_000
account_balance = 30_000

if transaction_amount <= 0:
    print("Invalid transaction")
elif transaction_amount <= account_balance:
    print("Sufficient balance")
else:
    print("Insufficient balance")

if transaction_amount >= 50_000:
    category = "High-value transaction"
elif transaction_amount >= 10_000:
    category = "Medium-value transaction"
elif transaction_amount >= 1:
    category = "Low-value transaction"
else:
    category = "Invalid transaction"
print(category)

# range() counts up to, but does not include, the stop value.
for batch_number in range(1, 4):
    print(f"Processing batch {batch_number}")

# Skip negative transactions; zero stops this list.
transactions = [1_500, -200, 5_000, 0, 7_500]
for transaction in transactions:
    if transaction < 0:
        continue
    if transaction == 0:
        break
    label = "High Value" if transaction >= 5_000 else "Normal Value"
    print(f"{label}: {transaction}")

# Nested loops: break stops only the current batch's inner loop.
batches = [[1_000, 6_000, -500, 3_000], [8_000, 0, 9_000]]
for batch in batches:
    for transaction in batch:
        if transaction < 0:
            continue
        if transaction == 0:
            break
        print(transaction)

# while loop with a counter and a dictionary of lists.
sales = {
    "Chennai": [1_000, 2_000, -500, 3_000],
    "Bangalore": [4_000, 5_000, 0, 6_000],
    "Hyderabad": [7_000, 8_000, 9_000],
}
for city, city_transactions in sales.items():
    index = 0
    count = 0
    amount = 0
    while index < len(city_transactions):
        transaction = city_transactions[index]
        index += 1  # Advance before continue so the loop makes progress.
        if transaction < 0:
            continue
        if transaction == 0:
            break
        count += 1
        amount += transaction
    print(f"{city}: Count = {count}, Total = {amount}")

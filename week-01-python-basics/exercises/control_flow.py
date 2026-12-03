# Week 1 control-flow practice: branches, loops, sentinels, and aggregation.

# Exercise 1: classify values in a transaction list.
transactions = [1_500, -200, 5_000, 0, 7_500, -100, 12_000]
for transaction in transactions:
    if transaction < 0:
        continue
    if transaction == 0:
        break
    if transaction >= 5_000:
        print(f"High Value: {transaction}")
    else:
        print(f"Normal Value: {transaction}")

# Exercise 2: nested for loops. A zero stops the current batch, then the
# outer loop continues with the next batch.
batches = [
    [1_000, 6_000, -500, 3_000],
    [8_000, 0, 9_000],
    [2_000, 4_000, 7_000],
]
for batch in batches:
    for transaction in batch:
        if transaction < 0:
            continue
        if transaction == 0:
            break
        label = "High Value" if transaction >= 5_000 else "Normal Value"
        print(f"{label}: {transaction}")

# Exercise 3: while loop, running total, and count.
transactions = [1_000, 2_500, -500, 6_000, 0, 8_000]
index = 0
total_amount = 0
valid_count = 0
while index < len(transactions):
    transaction = transactions[index]
    index += 1  # Must happen before continue.
    if transaction < 0:
        continue
    if transaction == 0:
        break
    total_amount += transaction
    valid_count += 1
print(f"Total amount: {total_amount}")
print(f"Valid transaction count: {valid_count}")

# Exercise 4: iterate through a 2D list with nested while loops.
batch_index = 0
while batch_index < len(batches):
    batch = batches[batch_index]
    batch_index += 1
    transaction_index = 0
    while transaction_index < len(batch):
        transaction = batch[transaction_index]
        transaction_index += 1
        if transaction < 0:
            continue
        if transaction == 0:
            break
        print(f"Processed transaction: {transaction}")

# Exercise 5: mix a for loop over regions with a while loop per region.
sales = {
    "Chennai": [1_000, 2_000, -500, 3_000],
    "Bangalore": [4_000, 5_000, 0, 6_000],
    "Hyderabad": [7_000, 8_000, 9_000],
}
for city, city_transactions in sales.items():
    transaction_index = 0
    count = 0
    amount = 0
    while transaction_index < len(city_transactions):
        transaction = city_transactions[transaction_index]
        transaction_index += 1
        if transaction < 0:
            continue
        if transaction == 0:
            break
        amount += transaction
        count += 1
    print(f"{city}: Count = {count}, Total = {amount}")

# Exercise 6: final dictionary aggregation assessment.
departments = {
    "IT": [1_000, 2_000, -500, 4_000],
    "HR": [3_000, 0, 5_000],
    "Finance": [6_000, 7_000, -1_000, 8_000],
}
for department, department_transactions in departments.items():
    total = 0
    count = 0
    for transaction in department_transactions:
        if transaction < 0:
            continue
        if transaction == 0:
            break
        total += transaction
        count += 1
    print(f"{department}: {total}, {count}")

# Expected final assessment output:
# IT: 7000, 3
# HR: 3000, 1
# Finance: 21000, 3

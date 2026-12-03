employees = ["Pradeep", "Arun", "Kumar", "Ravi", "Sakthi"]

# Print each employee and a personalized welcome message.
for employee in employees:
    print(employee)
    print(f"Welcome, {employee}")
    print(employee.upper())

# Iterate through the characters of a transaction ID.
transaction_id = "TXN123"
for character in transaction_id:
    print(character)

# Filter alphabetic and numeric characters and count the digits.
digit_count = 0
for character in transaction_id:
    if character.isalpha():
        print(f"Letter: {character}")
    if character.isdigit():
        print(f"Digit: {character}")
        digit_count += 1
print(f"Digit count: {digit_count}")

# Validate transaction ID prefixes.
transaction_ids = ["TXN100", "12345", "ABC", "TXN200", "67890"]
for transaction_id in transaction_ids:
    if transaction_id.startswith("TXN"):
        print(f"{transaction_id}: Valid transaction ID")
    else:
        print(f"{transaction_id}: Invalid transaction ID")

# range() uses an exclusive stop value; a negative step counts down.
for batch_number in range(1, 6):
    print(f"Processing batch {batch_number}")
for batch_number in range(5, 0, -1):
    print(f"Processing batch {batch_number}")

# Skip negative amounts and stop at zero.
transactions = [1_000, -500, 2_000, 0, 3_000, -100]
for transaction in transactions:
    if transaction < 0:
        continue
    if transaction == 0:
        break
    print(f"Processing transaction: {transaction}")

# Nested for loops: the inner loop visits transactions in the current batch.
batches = [
    [1_000, 2_000, 3_000],
    [4_000, -500, 6_000],
    [7_000, 0, 9_000],
]
for batch in batches:
    for transaction in batch:
        if transaction < 0:
            continue
        if transaction == 0:
            break  # Stop this batch; the outer loop proceeds to the next one.
        print(transaction)

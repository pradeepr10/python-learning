transactions = [1_000, 2_000, -500, 3_000, 0, 4_000]

# Process transactions; the index advances even when continue is used.
index = 0
while index < len(transactions):
    transaction = transactions[index]
    index += 1
    if transaction < 0:
        continue
    if transaction == 0:
        break
    print(f"Valid transaction: {transaction}")

# Nested while loops: break stops the current batch only.
batches = [
    [1_000, 2_000, -500, 3_000],
    [4_000, 0, 5_000],
    [6_000, 7_000, 8_000],
]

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

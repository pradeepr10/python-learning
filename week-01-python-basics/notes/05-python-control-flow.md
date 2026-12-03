# Lesson 05 – Python Control Flow

Control flow decides which statements run and how often they run. The Week 1 examples used validation, transaction processing, batches, city sales, and department totals.

## 1. `if`, `elif`, and `else`

An `if` branch runs when its condition is true. `elif` checks another condition only if earlier branches did not match. `else` handles the remaining cases. Indentation defines each block.

```python
transaction_amount = 25000
account_balance = 30000

if transaction_amount <= 0:
    print("Invalid transaction")
elif transaction_amount <= account_balance:
    print("Valid transaction")
else:
    print("Insufficient balance")
```

Order matters when ranges overlap. Check the highest threshold first:

```python
amount = 25000
if amount >= 50000:
    category = "High-value"
elif amount >= 10000:
    category = "Medium-value"
elif amount >= 1:
    category = "Low-value"
else:
    category = "Invalid"
```

The original exercise prompt's thresholds were `>= 50000`, `>= 10000`, and `>= 1`; an implementation should preserve those thresholds and put them in descending order.

## 2. Nested conditions

A condition can appear inside another branch when the second decision only matters after the first succeeds. Keep nesting shallow when possible.

```python
amount = 25000
balance = 30000
account_active = True

if account_active:
    if amount > 0:
        if amount <= balance:
            print("Process transaction")
        else:
            print("Insufficient balance")
    else:
        print("Amount must be positive")
else:
    print("Account is inactive")
```

Some nested conditions can be combined with `and`, but separate branches can be easier to read when each case needs its own response.

## 3. `for` loops

A `for` loop visits items in an iterable, such as a string, list, or dictionary.

```python
employees = ["Pradeep", "Arun", "Kumar"]
for employee in employees:
    print(f"Welcome, {employee}")

transaction_id = "TXN123"
for character in transaction_id:
    print(character)
```

The loop variable holds the current item, not its index. Use a clear variable name (`transaction`, `city`) instead of a vague name or a copy of the same value.

## 4. `range()`

`range(stop)` counts from zero up to, but not including, `stop`. `range(start, stop, step)` lets you choose a start and step.

```python
for batch_number in range(1, 6):
    print(f"Processing batch {batch_number}")  # 1 through 5

for batch_number in range(5, 0, -1):
    print(batch_number)  # 5 through 1
```

The stop is exclusive. A step of zero is invalid. A negative step counts down; the start and stop must be ordered appropriately for the step.

## 5. `while` loops and counters

A `while` loop repeats while its condition is true. It is useful when progress depends on a condition, but the program must update the state so it can finish.

```python
transactions = [1000, 2000, -500, 3000, 0, 4000]
index = 0

while index < len(transactions):
    transaction = transactions[index]
    index += 1  # Advance before any continue

    if transaction < 0:
        continue
    if transaction == 0:
        break
    print(f"Valid transaction: {transaction}")
```

The loop processes positive transactions, skips the negative amount, and stops at zero. The `index` increment occurs before `continue`; otherwise the same negative value would be processed forever.

## 6. `break` and `continue`

- `continue` skips the rest of the current loop iteration and proceeds to the next one.
- `break` exits the nearest enclosing loop. In nested loops, it does not exit every loop.

```python
transactions = [1500, -200, 5000, 0, 7500]
for amount in transactions:
    if amount < 0:
        continue
    if amount == 0:
        break
    label = "High Value" if amount >= 5000 else "Normal Value"
    print(f"{label}: {amount}")
```

For this loop, negative values are ignored, zero stops processing, and later values after zero are never reached.

## 7. Nested loops

A nested loop runs the inner loop for each outer-loop item. For a 2D list, the outer loop variable is already an inner list.

```python
batches = [
    [1000, 6000, -500, 3000],
    [8000, 0, 9000],
    [2000, 4000, 7000],
]

for batch in batches:
    for transaction in batch:
        if transaction < 0:
            continue
        if transaction == 0:
            break  # Stop this batch; outer loop moves to the next batch
        label = "High Value" if transaction >= 5000 else "Normal Value"
        print(f"{label}: {transaction}")
```

The `break` exits only the inner loop. The next batch is still processed.

Nested `while` loops need separate indexes. Initialize the inner index again for every outer item, and advance it before `continue`:

```python
batch_index = 0
while batch_index < len(batches):
    transaction_index = 0
    batch = batches[batch_index]
    batch_index += 1

    while transaction_index < len(batch):
        transaction = batch[transaction_index]
        transaction_index += 1
        if transaction < 0:
            continue
        if transaction == 0:
            break
        print(transaction)
```

## 8. Mixed `for` and `while` loops

Choose each loop for the job it fits. A `for` loop can select each batch while a `while` loop scans until a sentinel such as zero:

```python
batches = [[1000, 2000, 0, 3000], [4000, -500, 6000]]

for batch_number, batch in enumerate(batches, start=1):
    index = 0
    while index < len(batch):
        transaction = batch[index]
        index += 1
        if transaction < 0:
            continue
        if transaction == 0:
            break
        print(f"Batch {batch_number}: {transaction}")
```

The `for` handles a known collection of batches; the `while` handles the current batch's stop condition.

## 9. Iterating over dictionaries containing lists

A dictionary stores key-value pairs. Iterating directly over a dictionary visits keys. Use `sales[city]` to fetch the value, or `.items()` to get each key and value together.

```python
sales = {
    "Chennai": [1000, 2000, -500, 3000],
    "Bangalore": [4000, 5000, 0, 6000],
    "Hyderabad": [7000, 8000, 9000],
}

for city, transactions in sales.items():
    count = 0
    amount = 0
    for transaction in transactions:
        if transaction < 0:
            continue
        if transaction == 0:
            break  # Ends this city's inner loop only
        amount += transaction
        count += 1
    print(f"{city}: Count = {count}, Total = {amount}")
```

For the example, Chennai has count `3` and total `6000`; Bangalore has count `2` and total `9000`; Hyderabad has count `3` and total `24000`.

Dictionary with list values differs from a 2D list:

```python
for batch in batches:                 # batch is an inner list
    ...

for city in sales:                    # city is a key
    transactions = sales[city]        # look up the associated list
```

`.items()` is often clearer when both key and value are needed.

## 10. Practical transaction aggregation

The final exercise combined dictionary iteration, nested loops, conditions, `continue`, `break`, counters, and a running total:

```python
departments = {
    "IT": [1000, 2000, -500, 4000],
    "HR": [3000, 0, 5000],
    "Finance": [6000, 7000, -1000, 8000],
}

for department, transactions in departments.items():
    total = 0
    count = 0
    for transaction in transactions:
        if transaction < 0:
            continue
        if transaction == 0:
            break
        total += transaction
        count += 1
    print(f"{department}: {total}, {count}")
```

Expected output:

```text
IT: 7000, 3
HR: 3000, 1
Finance: 21000, 3
```

The `>= 5000` branch in the original final exercise did not change the calculation because both branches added the amount and count. If high-value transactions need different treatment, make the behavior different in that branch.

## Common mistakes

- Using multiple independent `if` statements when the cases should be mutually exclusive; prefer an `if`/`elif` chain.
- Checking a lower threshold first, making higher categories unreachable.
- Forgetting indentation or mixing tabs and spaces.
- Forgetting that `range()` excludes its stop value.
- Creating an infinite `while` loop by failing to update its counter.
- Placing `index += 1` after a `continue` path, so the index never advances.
- Assuming `break` exits all nested loops. It exits only the nearest loop.
- Reusing the wrong loop variable or iterating a dictionary while expecting its values; direct dictionary iteration yields keys.
- Resetting a total or count in the wrong place. For per-city totals, initialize them once per city, before its inner loop.
- Updating counters or totals for values that were meant to be skipped or occur after the stop marker.

## Interview points

- Compare `for` and `while`: iterate over known items versus repeat while a condition holds.
- Explain the difference between `break` and `continue`, especially inside nested loops.
- Trace a loop by writing down the current item, index, branch taken, and accumulator after each iteration.
- Explain why a `while` loop needs progress and how `continue` can accidentally prevent it.
- Explain what direct dictionary iteration returns, and compare key lookup with `.items()`.
- Describe where to initialize an accumulator for an overall total versus a per-group total.
- State the effect of the sentinel zero in the transaction examples: it ends processing for the current list or inner loop; negative amounts are skipped.

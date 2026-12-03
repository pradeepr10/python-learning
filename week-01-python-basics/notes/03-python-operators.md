# Lesson 03 – Python Operators

Operators perform calculations, compare values, combine conditions, or update variables. An expression combines values and operators and produces a result.

```python
monthly_salary = 75000
annual_salary = monthly_salary * 12
print(annual_salary)  # 900000
```

## 1. Arithmetic operators

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` | Addition | `8 + 3` | `11` |
| `-` | Subtraction | `8 - 3` | `5` |
| `*` | Multiplication | `8 * 3` | `24` |
| `/` | True division | `7 / 2` | `3.5` |
| `//` | Floor division | `7 // 2` | `3` |
| `%` | Remainder | `7 % 2` | `1` |
| `**` | Exponentiation | `2 ** 3` | `8` |

`/` returns a float, even when the quotient is a whole number. `//` rounds down toward negative infinity, so `-7 // 2` is `-4`.

A useful remainder example is checking whether a number is even:

```python
number = 24
print(number % 2 == 0)  # True
```

Parentheses make the intended order clear. Python evaluates multiplication and division before addition and subtraction; use parentheses when an expression could be misread.

## 2. Assignment and augmented assignment

`=` assigns a value; it does not ask whether two values are equal.

```python
total = 0
total = total + 250
total += 250  # Same update; total is now 500
```

Other augmented forms include `-=`, `*=`, `/=`, `//=`, and `%=`. They are common in running totals and counters.

## 3. Comparison operators

Comparisons produce a Boolean (`True` or `False`).

| Operator | Meaning |
|---|---|
| `==` | Equal to |
| `!=` | Not equal to |
| `>` / `<` | Greater than / less than |
| `>=` / `<=` | Greater than or equal to / less than or equal to |

```python
transaction_amount = 25000
account_balance = 30000

print(transaction_amount > 0)                 # True
print(transaction_amount <= account_balance)  # True
```

Python also supports chained comparisons:

```python
score = 82
print(0 <= score <= 100)  # True
```

This means `0 <= score and score <= 100`.

## 4. Logical operators

Use `and`, `or`, and `not` to combine or invert Boolean conditions.

```python
amount = 25000
balance = 30000
is_valid = amount > 0 and amount <= balance

if is_valid:
    print("Transaction can be processed")
```

- `and` is true only when both conditions are true.
- `or` is true when at least one condition is true.
- `not` reverses a Boolean result.

Python short-circuits: with `and`, it skips the right side once the left side is false; with `or`, it skips the right side once the left side is true. This can prevent unsafe checks:

```python
name = "Pradeep"
if name and name[0].isupper():
    print("Name starts with an uppercase letter")
```

## 5. Membership and identity

`in` and `not in` check membership in a string or collection.

```python
"TXN" in "TXN123"          # True
"SQL" in ["Python", "SQL"] # True
```

`is` and `is not` check whether two references point to the same object. Use `==` for value equality. A standard identity check is `value is None`.

```python
manager = None
if manager is None:
    print("No manager assigned")
```

## 6. Truthiness

Conditions can use values directly, not just comparisons. Python treats `False`, `None`, numeric zero, and empty strings or collections as false; most other values are true. This behavior is called truthiness.

```python
customer_name = "Pradeep"
if customer_name:
    print("A customer name was supplied")

records = []
if not records:
    print("There are no records")
```

Use this for simple presence or emptiness checks. If the distinction between `None`, zero, and an empty value matters, compare explicitly (for example, `value is None`).

## 7. Operator precedence

Parentheses are evaluated first, then exponentiation, multiplication/division/remainder, addition/subtraction, comparisons, `not`, `and`, and `or` (from tighter to looser binding in these groups).

```python
eligible = age >= 18 and has_id
```

When a condition gets complicated, parentheses and named intermediate variables make it easier to review.

## Common mistakes

- Writing `=` in a condition instead of `==`.
- Confusing `and` with `or`, especially at boundary cases. Translate the requirement into a truth statement first.
- Assuming a value is false only when it is literally `False`; empty strings, empty collections, zero, and `None` are also falsey.
- Assuming `/` returns an integer, or assuming `//` always truncates toward zero.
- Using `is` to compare ordinary numbers or strings. Compare values with `==`.
- Forgetting that comparisons produce Booleans and that `and`/`or` short-circuit.
- Writing a dense condition without parentheses or named variables.

## Interview points

- Explain the difference between `/`, `//`, and `%`, including a negative-number example.
- Explain `==` (value equality) versus `is` (object identity); mention `is None` as the idiom.
- Describe short-circuit evaluation and give a safe guard example.
- Read a compound condition aloud, including its boundaries; chained comparisons are valid Python.
- Explain truthiness and name common falsey values.

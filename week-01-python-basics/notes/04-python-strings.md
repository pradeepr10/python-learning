# Lesson 04 – Python Strings

A string (`str`) is an immutable sequence of Unicode characters. You can inspect and build new strings, but a string operation does not change the original string in place.

```python
customer_id = "CUST202612345"
transaction_id = "TXN202612010045"
```

## 1. Creating strings and indexing

Strings can use single or double quotes. Triple quotes are useful for multiline text. Indexing starts at zero; negative indexes count backward from the end.

```python
name = "Python"
print(name[0])   # P
print(name[-1])  # n
```

An out-of-range index raises `IndexError`. Strings are immutable, so `name[0] = "J"` raises `TypeError`; make a new string with a method or slicing instead.

## 2. Slicing

The general form is `text[start:stop:step]`. The start is included, the stop is excluded, and omitted values use sensible defaults.

```python
customer_id = "CUST202612345"
print(customer_id[:4])      # CUST
print(customer_id[4:])      # 202612345
print(customer_id[-4:])    # 2345
print(customer_id[::-1])   # 543216202TSUC
```

A step selects spaced characters. For example, `file_name[::2]` takes every second character. A negative step walks backward.

```python
transaction_id = "TXN202612010045"
print(transaction_id[3:11])  # 20261201
```

## 3. String methods

Methods return a result; assign it if you want to keep that result.

```python
raw_city = "  Chennai, India  "
city = raw_city.strip()                   # "Chennai, India"
city = city.replace("India", "IN")        # "Chennai, IN"
print(city.upper())                       # "CHENNAI, IN"
```

- `strip()` removes leading and trailing whitespace by default. `lstrip()` and `rstrip()` affect one side.
- `replace(old, new)` replaces occurrences and returns a new string. An optional third argument limits the number of replacements.
- `lower()`, `upper()`, `title()`, and `capitalize()` change letter casing in a new string.
- `startswith()` and `endswith()` test prefixes/suffixes; `isalpha()` and `isdigit()` classify characters.
- `find()` returns the first matching position or `-1`; `index()` raises `ValueError` if absent.

```python
transaction_id = "TXN123"
print(transaction_id.startswith("TXN"))  # True
```

## 4. f-strings

An f-string puts expressions inside `{}` and is a clear way to format output. It is the preferred style used in the Week 1 exercises.

```python
employee_name = "Pradeep"
monthly_salary = 75000
annual_salary = monthly_salary * 12
performance_score = 0.8765

print(f"Employee: {employee_name}; annual salary: {annual_salary:,}")
print(f"Performance: {performance_score:.2%}")  # 87.65%
print(f"Performance: {performance_score * 100:.2f}%")
```

Useful format specifiers include `:,` for thousands separators, `.2f` for two decimal places, and `:.2%` for a percentage with two decimal places. Expressions inside braces can calculate values, but complicated logic belongs in a separate statement.

## 5. Splitting and joining

`split(separator)` divides a string into a list. With no separator, it splits on runs of whitespace and ignores leading/trailing whitespace.

```python
record = "CUST123,ORD987,2500"
fields = record.split(",")
print(fields)  # ['CUST123', 'ORD987', '2500']
```

`join()` is called on the separator and combines an iterable of strings:

```python
employee_names = ["Pradeep", "Arun", "Kumar"]
print(" ".join(employee_names))  # Pradeep Arun
print(" | ".join(["Python", "SQL", "Fabric"]))
```

All items passed to `join()` must be strings. Convert numbers first:

```python
numbers = [100, 200, 300]
text = ",".join(str(number) for number in numbers)
print(text)  # 100,200,300
```

Round trip example:

```python
skills = ["Python", "SQL", "PySpark", "Fabric"]
encoded = ",".join(skills)
restored = encoded.split(",")
```

## 6. Regular expressions: introductory preview

Regular expressions (regex) describe text patterns. The Week 1 exercise used Python's `re` module for basic ID and number extraction. Treat regex as an introduction; robust validation and advanced pattern design need more practice.

Use raw strings such as `r"\d+"` so Python does not interpret backslashes before the regex engine does.

```python
import re

message = "Customer CUST12345 placed order ORD98765 for Rs. 2500"
customer_id = re.search(r"CUST\d+", message)
order_id = re.search(r"ORD\d+", message)
numbers = re.findall(r"\d+", message)

if customer_id and order_id:
    print(customer_id.group())  # CUST12345
    print(order_id.group())     # ORD98765
print(numbers)  # ['12345', '98765', '2500']
```

- `\d` means a digit; `+` means one or more of the preceding pattern.
- `re.search()` returns a match object for the first match, or `None`.
- `re.findall()` returns all non-overlapping matches as strings.
- Check the search result before calling `.group()` so a missing match does not cause an error.

## Common mistakes

- Forgetting the stop index is excluded (`text[:4]` has four characters).
- Using an index where slicing is safer; an overly long slice is allowed, while an invalid index fails.
- Expecting `strip()` to remove a particular substring. It strips characters from the ends; use `replace()` for a substring replacement.
- Forgetting that strings are immutable or that methods return a new string.
- Calling `",".join([100, 200])`; `join()` requires strings.
- Using `join` on the list instead of the separator: `",".join(items)`.
- Forgetting to escape regex syntax or to use a raw string; assuming `re.search()` always found a match.

## Interview points

- Describe strings as immutable sequences and explain indexing/slicing, including the exclusive stop.
- Explain why `strip()` and `replace()` return new strings.
- Compare `split()` and `join()` and state why join's items must be strings.
- Show f-string formatting with `:,`, `.2f`, or `%`.
- Explain the basic meanings of `\d`, `+`, `search()`, and `findall()`, and handle a missing match safely.

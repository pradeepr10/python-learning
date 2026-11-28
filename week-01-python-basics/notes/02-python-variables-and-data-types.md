# Lesson 02 – Python Variables, Data Types and Type Conversion

## 1. What is a variable?

A variable is a name used to refer to a value in a Python program.

Example:

```python
name = "Pradeep"
age = 27
salary = 75000
is_learning_python = True
```

Here:
- `name` refers to a string.
- `age` refers to an integer.
- `salary` refers to an integer.
- `is_learning_python` refers to a Boolean.

Python variables do not require explicit type declarations.

## 2. Variable naming conventions

Python variable names:
- Can contain letters, numbers and underscores.
- Cannot start with a number.
- Are case-sensitive.
- Cannot use reserved Python keywords.

Valid examples:

```python
customer_name = "Arun"
employee_id = 101
total_amount = 5000
```

Invalid examples:

```python
2name = "Arun"
customer-name = "Arun"
```

Python convention is to use `snake_case` for variable names.

## 3. Python built-in data types

### Integer – int

Stores whole numbers without decimal points.

```python
age = 27
quantity = 100
temperature = -5

print(type(age))
```

Output:

```text
<class 'int'>
```

### Float – float

Stores numbers with decimal points.

```python
price = 99.50
percentage = 85.75

print(type(price))
```

Output:

```text
<class 'float'>
```

### String – str

Stores text and characters.

Strings can use single or double quotes.

```python
name = "Pradeep"
city = 'Chennai'

print(type(name))
```

Output:

```text
<class 'str'>
```

### Boolean – bool

Stores either `True` or `False`.

```python
is_active = True
is_deleted = False

print(type(is_active))
```

Output:

```text
<class 'bool'>
```

Note: Python Boolean values start with capital letters.

### NoneType – None

Represents the absence of a value.

```python
manager = None

print(type(manager))
```

Output:

```text
<class 'NoneType'>
```

## 4. The type() function

The `type()` function identifies the data type of a value or variable.

```python
employee_id = 101
salary = 50000.50
employee_name = "Arun"
is_active = True
manager = None

print(type(employee_id))
print(type(salary))
print(type(employee_name))
print(type(is_active))
print(type(manager))
```

## 5. Dynamic typing

Python is dynamically typed.

This means we do not need to specify the variable's data type when creating it.

A variable can refer to values of different types at different points in the program.

```python
value = 100

print(type(value))

value = "Python"

print(type(value))
```

Output:

```text
<class 'int'>
<class 'str'>
```

Python determines the type at runtime.

## 6. Type conversion

Type conversion means converting a value from one data type to another.

Common conversion functions:

| Function | Purpose |
|---|---|
| `int()` | Converts to integer |
| `float()` | Converts to float |
| `str()` | Converts to string |
| `bool()` | Converts to Boolean |

### Convert string to integer

```python
age = "27"

age = int(age)

print(age)
print(type(age))
```

Output:

```text
27
<class 'int'>
```

### Convert string to float

```python
price = "250.50"

price = float(price)

print(price)
print(type(price))
```

Output:

```text
250.5
<class 'float'>
```

### Convert integer to string

```python
amount = 500

amount_text = str(amount)

print(amount_text)
print(type(amount_text))
```

### Convert float to integer

```python
price = 100.90

result = int(price)

print(result)
```

Output:

```text
100
```

Important: Converting a float to an integer removes the decimal portion. It does not round to the nearest integer.

## 7. Understanding conversion errors

Not every value can be converted into every data type.

Example:

```python
number = int("Python")
```

This raises:

```text
ValueError
```

Because `"Python"` cannot be converted into an integer.

Another example:

```python
number = int("100.50")
```

This also raises `ValueError`.

Why?

`int()` cannot directly convert a decimal-formatted string into an integer.

Correct approaches:

```python
int(float("100.50"))  # 100

float("100.50")       # 100.5
```

Compare:

```python
int("250")        # 250
float("250")      # 250.0

int("250.50")     # ValueError
float("250.50")   # 250.5
```

## 8. String concatenation

The `+` operator can combine strings.

```python
first_name = "Pradeep"
last_name = "Kumar"

full_name = first_name + " " + last_name

print(full_name)
```

Output:

```text
Pradeep Kumar
```

Numbers converted into strings can also be concatenated:

```python
print(str(500) + "100")
```

Output:

```text
500100
```

This is string concatenation, not mathematical addition.

## 9. Boolean conversion and truthiness

The `bool()` function converts values into Boolean values.

Python considers certain values false:

```python
print(bool(0))
print(bool(""))
print(bool(None))
print(bool([]))
```

Output:

```text
False
False
False
False
```

Examples of truthy values:

```python
print(bool(1))
print(bool(-1))
print(bool("Hello"))
print(bool([1, 2]))
```

Output:

```text
True
True
True
True
```

This concept is called **truthiness**.

It is useful when checking whether data is present, empty or missing.

## 10. Practical example – Customer information

```python
customer_name = "Rahul"
customer_age = "30"
purchase_amount = "2500.50"
is_customer_active = True

# Convert the values
customer_age = int(customer_age)
purchase_amount = float(purchase_amount)

# Display the values
print("Customer:", customer_name)
print("Age:", customer_age)
print("Purchase Amount:", purchase_amount)
print("Active:", is_customer_active)

# Display data types
print(type(customer_name))
print(type(customer_age))
print(type(purchase_amount))
print(type(is_customer_active))
```

This example demonstrates how raw string values can be converted into appropriate Python data types.

## 11. Why data types matter in data engineering

Data engineering involves collecting and transforming data from different sources.

For example:
- CSV files may contain numbers stored as text.
- API responses often contain JSON strings, numbers and Boolean values.
- Database columns have defined data types.
- Data transformations may require converting values into appropriate types.

Incorrect data types can cause:
- Calculation errors.
- Failed data transformations.
- Database insertion errors.
- Incorrect aggregations.
- Data quality issues.

Understanding Python data types is therefore an important foundation for Pandas, PySpark and Microsoft Fabric.

## 12. Practice questions

### Exercise 1 – Identify data types

```python
a = 100
b = 100.50
c = "100"
d = True
e = None
```

Identify the data type of each variable.

### Exercise 2 – Type conversion

Predict the output:

```python
print(int(25.99))
print(float("250"))
print(str(500) + "100")
print(bool(0))
print(bool(1))
```

Answers:

```text
25
250.0
500100
False
True
```

### Exercise 3 – Find the error

What happens when these statements execute?

```python
int("Python")
int("100.50")
float("100.50")
```

Answers:
- First: `ValueError`.
- Second: `ValueError`.
- Third: `100.5`.

### Exercise 4 – Build a customer record

Create variables for:
- Customer name.
- Customer age.
- Account balance.
- Account active status.

Print their values and data types.

**Lesson outcome:** You understand Python variables, built-in data types, dynamic typing, type conversion, conversion errors and truthiness.
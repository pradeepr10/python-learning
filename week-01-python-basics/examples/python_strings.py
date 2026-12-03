import re

customer_id = "CUST202612345"
transaction_id = "TXN202612010045"
file_name = "sales_report_2026.csv"

# Indexing and slicing: stop positions are excluded.
print(customer_id[:4])        # CUST
print(customer_id[4:])        # 202612345
print(transaction_id[-4:])    # 0045
print(transaction_id[3:11])   # 20261201
print(customer_id[::-1])     # reversed customer ID
print(file_name[::2])        # every second character

# String methods return new strings; the original remains unchanged.
raw_city = "  Chennai, India  "
city = raw_city.strip().replace("India", "IN")
print(city)
print("report" in file_name)

# Split a delimited row into fields, then join strings with a separator.
record = "CUST123,ORD987,2500"
fields = record.split(",")
print(fields)
print(" | ".join(fields))
numbers = [100, 200, 300]
print(",".join(str(number) for number in numbers))

# f-string formatting.
monthly_salary = 75_000
performance_score = 0.8765
print(f"Annual salary: {monthly_salary * 12:,}")
print(f"Performance: {performance_score:.2%}")

# Introductory regex: search for IDs and collect number strings.
message = "Customer CUST12345 placed order ORD98765 for Rs. 2500"
customer_match = re.search(r"CUST\d+", message)
order_match = re.search(r"ORD\d+", message)
if customer_match and order_match:
    print(customer_match.group(), order_match.group())
print(re.findall(r"\d+", message))

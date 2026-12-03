import re

message = "Customer CUST12345 placed order ORD98765 for Rs. 2500"

# Extract customer ID, order ID, amount, and all digit sequences.
customer_match = re.search(r"CUST\d+", message)
order_match = re.search(r"ORD\d+", message)
amount_match = re.search(r"Rs\.\s*(\d+)", message)
all_numbers = re.findall(r"\d+", message)

if customer_match:
    print(customer_match.group())
if order_match:
    print(order_match.group())
if amount_match:
    print(amount_match.group(1))
print(all_numbers)
print(bool(re.search(r"Customer", message)))

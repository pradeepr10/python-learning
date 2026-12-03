customer_id = "CUST202612345"
transaction_id = "TXN202612010045"
file_name = "sales_report_2026.csv"

# Slices include the start index and exclude the stop index.
print(customer_id[:4])       # CUST
print(customer_id[4:])       # 202612345
print(transaction_id[-4:])   # 0045
print(transaction_id[3:11])  # 20261201
print(customer_id[::-1])     # Reverse the string
print(file_name[::2])        # Every second character
print(file_name[:12])        # sales_report

# Demonstrate replace() and strip() returning new strings.
updated_file_name = file_name.replace("report", "summary")
raw_city = "  Chennai  "
print(updated_file_name)
print(raw_city.strip())

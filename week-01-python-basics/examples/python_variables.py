customer_name = "Rahul"
customer_age = "30"
purchase_amount = "2500.50"
is_customer_active = True

# Convert the values
customer_age = int(customer_age)
purchase_amount = float(purchase_amount)

# Display the values and their data types
print("Customer:", customer_name)
print("Age:", customer_age)
print("Purchase Amount:", purchase_amount)
print("Active:", is_customer_active)

print(type(customer_name))
print(type(customer_age))
print(type(purchase_amount))
print(type(is_customer_active))
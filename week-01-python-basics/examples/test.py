# Net sales when the gross sales figure is a daily amount.
daily_sales = 250_000
number_of_days = 5
returned_sales = 15_000

net_sales = daily_sales * number_of_days - returned_sales
print(f"Net sales: {net_sales:,}")

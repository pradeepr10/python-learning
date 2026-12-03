employee_names = ["Pradeep", "Arun", "Kumar"]
skills = ["Python", "SQL", "PySpark", "Fabric"]
numbers = [100, 200, 300, 400]
columns = ["employee_id", "employee_name", "salary", "department"]

# join() is called on the separator; each item must be a string.
print(" ".join(employee_names))
print(" | ".join(skills))
print(",".join(str(number) for number in numbers))
print(",".join(columns))

# Split the joined skills string back into a list.
skills_text = ",".join(skills)
print(skills_text.split(","))

# This would raise TypeError because numbers contains integers:
# ",".join(numbers)

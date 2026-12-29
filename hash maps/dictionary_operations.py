student = {}

# Insert
student["name"] = "Zeeshan"

# Insert another value
student["age"] = 21

# Access
print(student["name"])

# Update
student["age"] = 22

# Check whether key exists
if "age" in student:
    print(student["age"],"Found")

# Delete
del student["age"]

print(student)
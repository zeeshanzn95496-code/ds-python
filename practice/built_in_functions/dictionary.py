seen = {}

# Store key-value pair
seen[10] = 0
seen[20] = 1

# Access value using key
print(seen[10])

# Safely access a key
print(seen.get(30, -1))

# Check whether key exists
if 20 in seen:
    print("Found")

# Delete key
del seen[10]

# Loop through keys and values
for key, value in seen.items():
    print(key, value)
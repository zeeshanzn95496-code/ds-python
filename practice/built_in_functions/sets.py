numbers = [1, 2, 2, 3, 4, 4]

# Create a set (stores unique values)
seen = set(numbers)

# Add an element
seen.add(5)

# Check existence
print(3 in seen)

# Remove an element
seen.remove(3)

# Safely remove if present
seen.discard(10)

# Set union
print({1, 2} | {2, 3})

# Set intersection
print({1, 2} & {2, 3})
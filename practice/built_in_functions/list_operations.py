numbers = [1, 2, 3, 4, 5]

# Reverse original list
numbers.reverse()

# Copy list
new_list = numbers.copy()

# Extend list with another list
numbers.extend([6, 7, 8])

# Concatenate two lists
a = [1, 2]
b = [3, 4]
c = a + b

# Check whether list is empty
if not numbers:
    print("Empty list")

# Remove duplicates (preserves insertion order)
unique = list(dict.fromkeys(numbers))
numbers = [10, 20, 30, 40]

# Check if all elements satisfy a condition
print(all(x > 0 for x in numbers))

# Check if at least one element satisfies a condition
print(any(x > 30 for x in numbers))

# Get index and element together
print(list(enumerate(numbers)))

# Combine two lists element by element
a = [1, 2, 3]
b = [4, 5, 6]

print(list(zip(a, b)))

# Convert values to integers
values = ["10", "20", "30"]
numbers = list(map(int, values))

# Filter elements based on a condition
even = list(filter(lambda x: x % 2 == 0, numbers))
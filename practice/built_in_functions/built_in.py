numbers = [10, 20, 30, 40, 50]

# Length of list
print(len(numbers))          # 5

# Access elements using index
print(numbers[0])            # 10
print(numbers[-1])           # 50 (last element)

# Add an element at the end
numbers.append(60)

# Insert at a particular index
numbers.insert(1, 15)

# Remove a particular value (first occurrence)
numbers.remove(30)

# Remove element using index and return it
removed = numbers.pop(2)

# Remove last element
numbers.pop()

# Clear the entire list
numbers.clear()

# Check whether an element exists
print(20 in numbers)   # True or False

# Find index of an element
print(numbers.index(20))

# Count occurrences   of an element
print(numbers.count(20))


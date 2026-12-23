numbers = [5, 2, 9, 1, 7]

# Sort original list in ascending order
numbers.sort()

# Sort original list in descending order
numbers.sort(reverse=True)

# Return a new sorted list without changing original
new_numbers = sorted(numbers)

# Sort based on custom key
words = ["apple", "kiwi", "banana"]
words.sort(key=len)

print(words)
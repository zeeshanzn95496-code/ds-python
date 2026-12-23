numbers = [10, 20, 30, 40]

# Normal loop
for num in numbers:
    print(num)

# Loop using indexes
for i in range(len(numbers)):
    print(i, numbers[i])

# Enumerate gives index and value together
for i, num in enumerate(numbers):
    print(i, num)

# Range with starting and ending values
for i in range(1, 5):
    print(i)

# Reverse loop
for i in range(len(numbers) - 1, -1, -1):
    print(numbers[i])
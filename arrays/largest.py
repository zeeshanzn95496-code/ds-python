numbers = [12, 45, 7, 89, 23, 56]

largest = numbers[0]

for i in range(len(numbers)):
    if numbers[i]>largest:
        largest=numbers[i]

print(largest)
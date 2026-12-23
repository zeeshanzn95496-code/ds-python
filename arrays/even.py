numbers = [12, 7, 9, 20, 33, 44, 51, 60]

even = []
odd = []

for i in range(len(numbers)):
    if numbers[i] % 2 == 0:
        even.append(numbers[i])
    else:
        odd.append(numbers[i])

print("Even:", even)
print("Odd:", odd)
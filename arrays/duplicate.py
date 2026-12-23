numbers = [1, 1, 2, 2, 3, 4, 4, 5]

n = len(numbers)

position = 1

for i in range(1, n):

    if numbers[i] != numbers[position - 1]:

        numbers[position] = numbers[i]

        position += 1

print(numbers[:position])
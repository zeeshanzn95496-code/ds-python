numbers = [2, 3, -2, 4]

max_product = numbers[0]
min_product = numbers[0]
answer = numbers[0]

for i in range(1, len(numbers)):

    if numbers[i] < 0:
        max_product, min_product = min_product, max_product

    max_product = max(numbers[i], max_product * numbers[i])
    min_product = min(numbers[i], min_product * numbers[i])

    answer = max(answer, max_product)

print(answer)
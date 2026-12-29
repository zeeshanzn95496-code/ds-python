numbers = [2, 7, 11, 15]
target = 9

seen = {}

for i in range(len(numbers)):

    required = target - numbers[i]

    if required in seen:
        print([seen[required], i])
        break

    seen[numbers[i]] = i
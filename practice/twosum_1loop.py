numbers = [3, 8, 12, 5, 7]
target = 13
found = False
seen = {}
n = len(numbers)

for i in range(0, n):
    required = target - numbers[i]

    if required in seen:
        print([seen[required], i])
        found = True
        break

    seen[numbers[i]] = i

if not found:
    print("error")
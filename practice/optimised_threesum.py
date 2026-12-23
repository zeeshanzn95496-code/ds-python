numbers = [2, 7, 15, 11]
target = 20

n = len(numbers)
found = False

for i in range(n):

    seen = {}

    for j in range(i + 1, n):

        required = target - numbers[i] - numbers[j]

        if required in seen:
            print("Triplet indices:", [i, seen[required], j])
            found = True
            break

        seen[numbers[j]] = j

    if found:
        break

if not found:
    print("No triplet found")
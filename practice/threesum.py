numbers = [2, 7, 15, 11]
target = 20
n = len(numbers)
found = False

for i in range(0, n):
    for j in range(i + 1, n):
        for k in range(j+1,n):
          if numbers[i] + numbers[j]+numbers[k] == target:
            print([i,j,k])
            found = True
            break
    if found:
        break

if not found:
    print("error")

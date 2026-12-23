numbers = [10, 20, 30, 40, 50]
n = len(numbers)
rev = []

for i in range(n - 1, -1, -1):
    rev.append(numbers[i])

print(rev) 

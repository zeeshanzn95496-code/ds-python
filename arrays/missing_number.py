numbers = [0, 1, 3, 4]
n = len(numbers)
expected_sum = n * (n + 1) // 2

actual_sum = 0

for i in range(n):
    actual_sum = actual_sum + numbers[i]
    
missing = expected_sum - actual_sum

print("Missing number:", missing)
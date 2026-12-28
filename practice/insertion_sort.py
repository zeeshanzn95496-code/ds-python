arr = [7, 6, 4, 8, 9, 3, 1, 5]
n = len(arr)

for i in range(1, n):
    key = arr[i]
    j = i - 1
    # Shift elements of arr[0..i-1] that are greater than key one slot right
    while j >= 0 and arr[j] > key:
        arr[j + 1] = arr[j]
        j -= 1
    arr[j + 1] = key
print(arr)

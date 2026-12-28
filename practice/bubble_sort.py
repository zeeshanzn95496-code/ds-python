arr = [7, 6, 4, 8, 9, 3, 1, 5]
n = len(arr)

for i in range(n - 1):
    swapped = False
    for j in range(0, n - i - 1):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
            swapped = True
    # Stop early if no swaps occurred during this pass
    if not swapped:
        break

print(arr)

arr1 = [1, 3, 5]
arr2 = [2, 4, 6]

result = []

i = 0
j = 0

# Step 1: Compare elements from both arrays
while i < len(arr1) and j < len(arr2):

    if arr1[i] < arr2[j]:
        result.append(arr1[i])
        i += 1

    else:
        result.append(arr2[j])
        j += 1

# Step 2: Add remaining elements from arr1
while i < len(arr1):
    result.append(arr1[i])
    i += 1

# Step 3: Add remaining elements from arr2
while j < len(arr2):
    result.append(arr2[j])
    j += 1

print("Merged array:", result)
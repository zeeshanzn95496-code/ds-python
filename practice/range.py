# 1. What range(0, 1, -1) actually produces
print("range(0, 1, -1):", list(range(0, 1, -1)))  # [] (empty)

# 2. Contrast with working ranges
print("range(0, 5, 1): ", list(range(0, 5, 1)))   # [0, 1, 2, 3, 4]
print("range(5, 0, -1):", list(range(5, 0, -1)))  # [5, 4, 3, 2, 1]
print("range(1, -1, -1):", list(range(1, -1, -1))) # [1, 0]

# 3. Practical example: iterating backwards through a frequency array
freq = [2, 1, 0]  # counts for 'a', 'b', 'c'
for i in range(len(freq) - 1, -1, -1):  # 2 -> 1 -> 0
    print(f"index {i}, count {freq[i]}")
    
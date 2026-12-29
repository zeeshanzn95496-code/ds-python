m = [1, 2, 3, 4, 5, 4, 3, 2, 5]
n = [35, 6, 89, 7, 6, 5, 4, 4, 9]

# Step 1: Prestore counts from m
hash_list = [0] * 11
for i in m:
    hash_list[i] += 1

# Step 2: Fetching
for num in n:
    if num < len(hash_list):
        print(num, "->", hash_list[num])
    else:
        print(num, "-> 0")
     

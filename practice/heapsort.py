import heapq

arr = [7, 6, 4, 8, 9, 3, 1, 5]
n = len(arr)

# 1. Rearranging arr into a valid min-heap 
heapq.heapify(arr)

# Poping the smallest element n times into a new sorted list
sorted_arr = []
for i in range(0, n):
    smallest = heapq.heappop(arr)
    sorted_arr.append(smallest)

print(sorted_arr)


numbers = [2, 7, 11, 15]
target = 9

left = 0
right = len(numbers) - 1
found = False

while left < right:
    total = numbers[left] + numbers[right]
    
    if total == target:
        print("found:", numbers[left], numbers[right])
        found = True
        break
    elif total < target:
        left += 1
    else:
        right -= 1

if not found:
    print("error")

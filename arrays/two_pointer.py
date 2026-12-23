numbers = [1, 3, 4, 6, 8, 9]
target = 12

left = 0
right =len(numbers)- 1

while left < right:

    total = numbers[left] + numbers[right]

    if total == target:
        print("Pair found:", numbers[left], numbers[right])
        break

    elif total < target:
        left += 1

    else:
        right -= 1

else:
    print("No pair found")



    #right = -1   # Assigns negative one
#right -= 1   # Decreases right by one
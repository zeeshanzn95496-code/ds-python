numbers = [12, 45, 7, 89, 23, 56]
n=len(numbers)
largest=numbers[0]
second=numbers[0]
for i in range(0,n):
    if numbers[i]>largest:
        second=largest
        largest=numbers[i]
    elif numbers[i]>second and numbers[i]!=largest:
        second=numbers[i]
print(second)            
    
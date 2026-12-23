numbers = [12, 7, 9, 20, 33, 44, 51, 60]
even=[]
total=0
for i in range(len(numbers)):
    if numbers[i]%2==0:
       even.append(numbers[i])
       total=total+numbers[i]
print(even)
print("total of even numbers is:",total)        
    
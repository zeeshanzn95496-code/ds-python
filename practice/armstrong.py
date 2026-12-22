n = 153
num = n
count = 0

while num > 0:
    last = num % 10
    count += last ** 3 
    num = num // 10
if count==n:
    print(count)
    print("armstrong")
else:
    print(count)
    print("not an armstrong")


  
    
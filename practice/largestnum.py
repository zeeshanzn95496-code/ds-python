number=[-2,-6,-4,-3,0]
n=len(number)
max_num=number[0]
for i in range(0,n):
     if number[i]>max_num:
          max_num=number[i]
print(max_num)         
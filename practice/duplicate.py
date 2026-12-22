num=[2,3,4,5,6,5,4,3,1,6,7,8]
dup=[]

for i in num:
    
   if i not in dup:
     dup.append(i)
     
print(dup)    
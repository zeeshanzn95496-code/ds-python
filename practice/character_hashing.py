m = ['a', 'z', 'y', 'b', 'a', 'b', 'b']
hash_list = [0] * 26

for i in m:
    index = ord(i) - 97          
    hash_list[index] += 1

for index in range(len(hash_list)):  
    if hash_list[index] > 0:
        char = chr(index + 97)       
        print(f"{char} appears {hash_list[index]} times")

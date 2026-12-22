n = 1234
num = n
result = 0

while num > 0:
    last = num % 10
    result = result * 10 + last
    num = num // 10
if last==n:
    print(result)
    print("palindrome")
else:
    print(result)
    print("not a palindrome")


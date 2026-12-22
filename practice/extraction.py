n = 5873
num = n

while num > 0:
    last = num % 10
    print(last)  # Print the extracted digit
    num = num // 10 # Remove the last digit from num

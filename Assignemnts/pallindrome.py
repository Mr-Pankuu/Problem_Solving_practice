'''Here is the palindrome number program in python'''

num = int(input("Enter a number: "))
temp = num
sum = 0
while temp > 0:
    digit = temp % 10
    sum = sum * 10 + digit
    temp //= 10
if num == sum:
    print(num, "is a palindrome number")
else:
    print(num, "is not a palindrome number")
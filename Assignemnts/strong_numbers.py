'''This is a program to check the strong number in python'''
num = int(input("Enter a number: "))
temp = num

while temp > 0:
    digit = temp % 10
    fact = 1
    for i in range(1, digit + 1):
        fact *= i
    sum += fact
    temp //= 10

if num == sum:
    print(num, "is a strong number")
else:
    print(num, "is not a strong number")
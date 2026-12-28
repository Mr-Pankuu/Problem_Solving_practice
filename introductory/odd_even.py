# write a program to check the given number is even or odd
'''Steps:
1.Take a int input from user
2.Use condition to check the even or odd
3.Print even or odd'''

number = int(input("Enter the number: "))
'''if number%2==0:
    print(f'The number {number} is even')
else:
    print(f'The given number {number} is odd')'''

'''Using floor division
if (number//2)*2==number:
    print(f'The number {number} is even')
else:
    print(f'The given number {number} is odd')'''

'''Using And operatior 
if number&1==0:
    print(f'The number {number} is even')
else:
    print(f'The given number {number} is odd')
'''

'''Using And operatior 
if number|1==number+1:
    print(f'The number {number} is even')
else:
    print(f'The given number {number} is odd')'''

'''out = number%2
match out:
    case 0:
        print(f'The number {number} is even')
    case 1:
        print(f'The number {number} is odd')'''

# using list

l1= ['even','odd']
print(l1[number%2])


''' sum of continous natural numbers'''

n = int(input("Enter number: "))

# res = 0
# for i in range(1, n+1):
#     res += i
# print(res)

'''Output
---------------------------
Enter number: 5
15'''


'''Sum of n total even numbers'''
# res = 0
# for i in range(2, n+1, 2):
#     res += i
# print(res)

'''Output
----------------------------
Enter number: 10
30'''

# res = 0
# for i in range(1, n+1, 2):
#     res += i
# print(res)

'''Output of odd 
Enter number: 10
25'''

'''Squares'''
# res = 0
# for i in range(1, n+1):
#     res += i**2
# print(res)

'''Output
----------------------------
Enter number: 5
55''' 

'''Use formulas from math it will covert all into the bigO(1)'''


'''Factorial method if n=5 1*2*3*4*5'''
# res = 1
# for i in range(1, n+1):
#     res *= i
# print(res)


'''Assignement
1. product of 1 to n even number
2. product of n even number
3. product of 1 to n odd number
4. product of n odd number'''


'''factor of n number
input = 10
output
Enter number: 10
10 % 1 == 0
10 % 2 == 0
10 % 5 == 0
10 % 10 == 0
'''

# for i in range(1,n+1):
#     if n%i == 0:
#         print(f'{n} % {i} == 0')

# for i in range(1,(n//2)+1):
#     if n%i == 0:
#         # print(f'{n} % {i} == 0')
#         print(i,end=" ")
# print(n)

'''Output
Enter number: 10
1 2 5 10'''


'''counting
'''
# count=1
# for i in range(1,n+1):
#     if n%i == 0:
#         # print(f'{n} % {i} == 0')
#         count+=1
# print(count)


'''Prime number'''
count=0
for i in range(2,(n//2)+1):
    if n%i == 0:
        # print(f'{n} % {i} == 0')
        count+=1
        break
    
print(count)
if count==0:
    print(n, " is a prime number")
else:
    print(n, " is not a prime number")
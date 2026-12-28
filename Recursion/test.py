'''Q.1 Prime numbers'''

# n = int(input("Enter n: "))
# # for i in range(2, n*2):
# i = 2
# while n != 0:
#     if i==2 or i==3 or i==5:
#         print(i,end= " ")
#         n-=1
#     # elif i%2==0 or i%3==0:
#     #     pass
#     elif i%2!=0 and i%3!=0 and i%5!=0:
#         print(i,end=" ")
#         n-=1
#     i += 1


'''Q.2 Decimal to Binary'''
# n = int(input("Enter n: "))
# rem,add=0,""
# while n!= 0:
#     rem = n%2
#     n //= 2
#     add = str(rem) + add
# print(add)

'''Q.4 LCM'''
a = int(input("Enter a: "))
b = int(input("Enter b: "))

add, i= 1, 2
while (a!=1) and (b!=1):
    if a%i==0 and b%i==0:
        add *= i
        a //= i
    elif b%i==0 or a%i==0:
        add *= i
        a//=i
    i += 1

print(add)
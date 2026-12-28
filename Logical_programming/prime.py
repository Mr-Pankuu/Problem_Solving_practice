n = int(input("n: "))


'''N is prime or not'''

# count=0
# for i in range(2,(n//2)+1):
#     if n%i == 0:
#         # print(f'{n} % {i} == 0')
#         count+=1
#         break
    
# print(count)
# if count==0:
#     print(n, " is a prime number")
# else:
#     print(n, " is not a prime number")

'''1 to N prime numbers'''
# count=0

# for i in range(2,n+1):
#     count = 0
#     for j in range(2,i//2 + 1):
#         if i%j==0:
#             count+=1
#             break
    
#     if count == 0:
#         print(i,end=" ")


'''To print n prime numbers'''

prime_count = 0
i = 2
while prime_count<n:
    count = 0
    for j in range(2,i//2 + 1):
        if i%j==0:
            count+=1
            break
    if count == 0:
        print(i, end=" ")
        prime_count +=1
    i+=1
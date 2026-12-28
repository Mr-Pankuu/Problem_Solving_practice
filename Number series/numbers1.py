n = int(input("N: ")) # Here n is representing numbers of value

# for i in range(1, n+1):
#     print(i,end=" ")

'''Output
N: 5
1 2 3 4 5 '''

# for i in range(2, 2*n+1,2): #To getting the even numbers
#     print(i,end=" ")

'''Output
N: 5
2 4 6 8 10 '''

# for i in range(1, 2*n+1,2): #To getting the odd numbers
#     print(i,end=" ")

'''Output
N: 5
1 3 5 7 9'''

# for i in range(1,n+1):
#     print(i**2, end=" ") # for square of each i value
'''Output
N: 4
1 4 9 16 '''

# for i in range(1,n+1):
#     print(i**3, end=" ") # for cube of each i value

'''Output
N: 4
1 8 27 64'''

# for i in range(2*n-1, 0, -2): #odd number 
#     print(i,end=" ")

'''
N: 4
7 5 3 1 '''

# for i in range(2*n, 1, -2): #Even 2n number reverse
#     print(i,end=" ")

'''Output
N: 5
10 8 6 4 2 '''


#----------------------------------------------------
# to  get this like 2 1 3 4
#----------------------------------------------------

# for i in range(n):
#     if i%2==0:
#         print(i+2, end=" ")
#     else:
#         print(i, end=" ")
'''Output
N: 4
2 1 4 3 '''


# Fibonacci series
a,b=0,1
for i in range(n):
    print(a, end=" ")
    c = a+b
    a=b
    b=c
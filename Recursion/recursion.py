'''Recursion: A function calling itself is a recursive function. '''
# print("Using loops")
# for i in range(5):
#     print(i,end=' ')
# for i in range(3,-1,-1):
#     print(i,end=' ')

# print("\nUsing recursion")

def fun(n):
    if n<4:
        print(n,end=' ')
        fun(n+1)
    print(n,end=' ')

# fun(0)

def display_pos(n):
    if n != 1:
        display_pos(n-1)
    print(n,end=' ')

# n = int(input("\nEnter the number: "))
# display_pos(n)

'''Output is 
Enter the number: 10
1 2 3 4 5 6 7 8 9 10 '''

def display_neg(n):
    print(n,end=' ')
    if n != 1:
        display_neg(n-1)

n = int(input("\nEnter the number: "))
display_neg(n)

'''Output
Enter the number: 10
10 9 8 7 6 5 4 3 2 1 '''
'''Pattern Assignment - 2'''

num = int(input("Enter number: "))

# for i in range(num):
#     val = num
#     for j in range(num):
#         if i+j <= num-1:
#             print(val,end=" ")
#             val -= 1
#         else:
#             print(" ",end=" ")
#     print()

'''
Enter number: 4
4 3 2 1 
4 3 2   
4 3     
4  '''

# for i in range(num):
#     val = ord('A')
#     for j in range(num):
#         if i+j <= num-1:
#             print(chr(val),end=" ")
#             val += 1
#         else:
#             print(" ",end=" ")
#     print()


'''
Enter number: 4
A B C D 
A B C   
A B     
A    '''

# val = ord('A')
# for i in range(num):
#     for j in range(num):
#         if i+j <= num-1:
#             print(chr(val),end=" ")
#         else:
#             print(" ",end=" ")
#     print()
#     val += 1

'''
Enter number: 4
A A A A 
B B B   
C C     
D   '''

# val = ord('Z')
# for i in range(num):
#     for j in range(num):
#         if i+j <= num-1:
#             print(chr(val),end=" ")
#         else:
#             print(" ",end=" ")
#     print()
#     val -= 1
#     if val < ord('A'): val = ord('Z')

'''
Enter number: 4
Z Z Z Z 
Y Y Y   
X X     
W  '''

# for i in range(num):
#     val = ord('Z')

#     for j in range(num):
#         if i+j <= num-1:
#             print(chr(val),end=" ")
#             val -= 1
#             if val < ord('A'): val = ord('Z')
#         else:
#             print(" ",end=" ")
#     print()
''' output:
Enter number: 4
Z Y X W 
Z Y X   
Z Y     
Z       '''

# val = ord('A') + (num-1)
# for i in range(num):

#     for j in range(num):
#         if i+j <= num-1:
#             print(chr(val),end=" ")
            
#         else:
#             print(" ",end=" ")
#     print()
#     val -= 1
#     if val < ord('A'): val = ord('Z')
'''output
Enter number: 4
D D D D 
C C C   
B B     
A  '''


# for i in range(num):
#     val = ord('A') + (num-1)

#     for j in range(num):
#         if i+j <= num-1:
#             print(chr(val),end=" ")
#             val -= 1
#             if val < ord('A'): val = ord('Z')
            
#         else:
#             print(" ",end=" ")
#     print()
'''output
D C B A 
D C B   
D C     
D '''

# val = 1
# p = True
# for i in range(num):

#     for j in range(num):
#         if i+j <= num-1:
#             if p:
#                 print(val,end=" ")
#                 val += 1  
#                 p = False
#             else:
#                 print("*",end=" ") 
#                 p = True         
#         else:
#             print(" ",end=" ")
#     print()

'''output
Enter number: 4
1 * 2 * 
3 * 4   
* 5     
*    '''

val = ord('A') 
for i in range(num):

    for j in range(num):
        if i+j <= num-1:
            print(chr(val),end=" ")
            val += 1
            if val > ord('Z'): val = ord('A')
            
        else:
            print(" ",end=" ")
    print()

'''output
Enter number: 4
A B C D 
E F G   
H I     
J '''
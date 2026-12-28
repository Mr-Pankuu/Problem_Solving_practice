# Assignment 2 page 2
num = int(input("Enter number: "))



'''1
Enter number: 4
      1 
    2   
  3     
4 
'''
# val = 1
# for i in range(num):
#     for j in range(num):
#         if i+j == num-1:
#             print(val,end=" ")
#             val += 1
#             if val > 9: val = 1
#         else:
#             print(" ",end=" ")
#     print()


'''2
Enter number: 4
      A 
    B   
  C     
D'''
# val = ord('A')
# for i in range(num):
#     for j in range(num):
#         if i+j == num-1:
#             print(chr(val),end=" ")
#             val += 1
#             if val > ord('Z'): val = ord('A')
#         else:
#             print(" ",end=" ")
#     print()

'''3
Enter number: 4
      4 
    3   
  2     
1 '''

# val = num
# for i in range(num):
#     for j in range(num):
#         if i+j == num-1:
#             print(val,end=" ")
#             val -= 1
#             if val < 1: val = 9
#         else:
#             print(" ",end=" ")
#     print()

'''4
Enter number: 4
      Z 
    Y   
  X     
W   '''

# val = ord('Z')
# for i in range(num):
#     for j in range(num):
#         if i+j == num-1:
#             print(chr(val),end=" ")
#             val -= 1
#             if val < ord('A'): val = ord('Z')
#         else:
#             print(" ",end=" ")
#     print()

'''5
Enter number: 4
      D 
    C   
  B     
A '''
# val = ord('A') + (num - 1)
# for i in range(num):
#     for j in range(num):
#         if i+j == num-1:
#             print(chr(val),end=" ")
#             val -= 1
#             if val < ord('A'): val = ord('Z')
#         else:
#             print(" ",end=" ")
#     print()

'''6
Enter number: 4
      1 
    *   
  2     
* '''

# val = 1
# for i in range(num):
#     for j in range(num):
#         if i+j == num-1:
#             if i%2 == 0:
#                 print(val,end=" ")
#                 val += 1
#                 if val > 9: val = 1
#             else:
#                 print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

'''7
Enter number: 4
      A 
    B B 
  C C C 
D D D D 
'''

# val = ord('A')
# for i in range(num):
#     for j in range(num):
#         if i+j >= num-1:
#             print(chr(val),end=" ")

#         else:
#             print(" ",end=" ")
#     print()
#     val += 1
#     if val > ord('Z'): val = ord('A')


'''8
Enter number: 4
      A 
    A B 
  A B C 
A B C D '''
# for i in range(num):
#     val = ord('A')
#     for j in range(num):
#         if i+j >= num-1:
#             print(chr(val),end=" ")
#             val += 1
#             if val > ord('Z'): val = ord('A')
#         else:
#             print(" ",end=" ")
#     print()


'''9
Enter number: 4
      D 
    C C 
  B B B 
A A A A 
'''

val = ord('A') + (num - 1)
for i in range(num):
    for j in range(num):
        if i+j >= num-1:
            print(chr(val),end=" ")

        else:
            print(" ",end=" ")
    print()
    val -= 1
    if val < ord('A'): val = ord('Z')
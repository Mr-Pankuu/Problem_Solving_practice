# Assignment 1 continue
num = int(input("Enter num: "))

'''1
Enter num: 4
D       
C C     
B B B   
A A A A '''
# val = ord('A') + (num - 1)
# for i in range(num):
#     for j in range(num):
#         if i >= j:
#             print(chr(val), end= " ")

            
#         else:
#             print(" ", end=" ")
#     print()
#     val -= 1
#     if val < ord('A'): val = ord('Z')


'''2
Enter num: 4
D       
D C     
D C B   
D C B A 
'''
# for i in range(num):
#     val = ord('A') + (num - 1)
#     for j in range(num):
#         if i >= j:
#             print(chr(val), end= " ")

#             val -= 1
#             if val < ord('A'): val = ord('Z')           
#         else:
#             print(" ", end=" ")
#     print()


'''3
D       
C B     
A Z Y   
X W V U '''
# val = ord('A') + (num - 1)
# for i in range(num):
#     for j in range(num):
#         if i >= j:
#             print(chr(val), end= " ")
#             val -= 1
#             if val < ord('A'): val = ord('Z')
            
#         else:
#             print(" ", end=" ")
#     print()

'''4
Enter num: 4
A A A A 
  B B B 
    C C 
      D 
'''
# val = ord('A') 
# for i in range(num):
#     for j in range(num):
#         if i <= j:
#             print(chr(val), end= " ")

            
#         else:
#             print(" ", end=" ")
#     print()
#     val += 1
#     if val < ord('A'): val = ord('Z')


'''5
Enter num: 4
A B C D 
  A B C 
    A B 
      A 
'''
# for i in range(num):
#     val = ord('A') 
#     for j in range(num):
#         if i <= j:
#             print(chr(val), end= " ")
#             val += 1
#             if val < ord('A'): val = ord('Z')
            
#         else:
#             print(" ", end=" ")
#     print()


'''6
Enter num: 4
A B C D 
  E F G 
    H I 
      J
'''
# val = ord('A') 
# for i in range(num):
#     for j in range(num):
#         if i <= j:
#             print(chr(val), end= " ")
#             val += 1
#             if val < ord('A'): val = ord('Z')
            
#         else:
#             print(" ", end=" ")
#     print()

'''7
Enter num: 4
1 1 1 1 
  2 2 2 
    3 3 
      4 
'''
# val = 1
# for i in range(num):
#     for j in range(num):
#         if i <= j:
#             print(val, end= " ")

#         else:
#             print(" ", end=" ")
#     print()

#     val += 1
#     if val > 9: val = 1

'''8
Enter num: 4
1 2 3 4 
  1 2 3 
    1 2 
      1
'''
# for i in range(num):
#     val = 1
#     for j in range(num):
#         if i <= j:
#             print(val, end= " ")
#             val += 1
#             if val > 9: val = 1
#         else:
#             print(" ", end=" ")
#     print()


'''9
Enter num: 4
4 3 2 1 
  4 3 2 
    4 3 
      4
'''

for i in range(num):
    val = num
    for j in range(num):
        if i <= j:
            print(val, end= " ")
            val -= 1
            if val < 1: val = 9
        else:
            print(" ", end=" ")
    print()

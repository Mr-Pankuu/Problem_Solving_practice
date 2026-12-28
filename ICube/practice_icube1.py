# Pattern Assignment:1 
num = int(input("Enter n: "))

'''1 
Enter n: 4
1       
2 2     
3 3 3   
4 4 4 4 '''

# val = 1
# for i in range(num):
#     for j in range(num):
#         if i >= j:
#             print(val, end= " ")
            
#         else:
#             print(" ", end=" ")
#     print()
#     val += 1
#     if val > 9: val = 1

'''2
Enter n: 4
1       
1 2     
1 2 3   
1 2 3 4 '''
# for i in range(num):
#     val = 1
#     for j in range(num):
#         if i >= j:
#             print(val, end= " ")
#             val += 1
#             if val > 9: val = 1
#         else:
#             print(" ", end=" ")
#     print()



'''3
Enter n: 4
1       
2 3     
4 5 6   
7 8 9 1 '''
# val = 1
# for i in range(num):
#     for j in range(num):
#         if i >= j:
#             print(val, end= " ")
#             val += 1
#             if val > 9: val = 1
#         else:
#             print(" ", end=" ")
#     print()


'''4
Enter n: 4
A       
B B     
C C C   
D D D D 
'''

# val = ord('A')
# for i in range(num):
#     for j in range(num):
#         if i >= j:
#             print(chr(val), end= " ")
            
#         else:
#             print(" ", end=" ")
#     print()
#     val += 1
#     if val > ord('Z'): val = ord('A')


'''5
Enter n: 4
A       
A B     
A B C   
A B C D'''
# for i in range(num):
#     val = ord('A')
#     for j in range(num):
#         if i >= j:
#             print(chr(val), end= " ")
#             val += 1
#             if val > ord('Z'): val = ord('A')
            
#         else:
#             print(" ", end=" ")
#     print()

'''6
Enter n: 4
A       
B C     
D E F   
G H I J 
'''

# val = ord('A')
# for i in range(num):
#     for j in range(num):
#         if i >= j:
#             print(chr(val), end= " ")
#             val += 1
#             if val > ord('Z'): val = ord('A')
            
#         else:
#             print(" ", end=" ")
#     print()

'''7
Enter n: 4
4       
3 3     
2 2 2   
1 1 1 1 
'''

# val = num
# for i in range(num):
#     for j in range(num):
#         if i >= j:
#             print(val, end= " ")

#         else:
#             print(" ", end=" ")
#     print()

#     val -= 1
#     if val < 1: val = 9

'''8
4       
4 3     
4 3 2   
4 3 2 1 
'''
# for i in range(num):
#     val = num
#     for j in range(num):
#         if i >= j:
#             print(val, end= " ")
#             val -= 1
#             if val < 1: val = 9
#         else:
#             print(" ", end=" ")
#     print()


'''9
Enter n: 4
Z       
Y Y     
X X X   
W W W W 
'''

val = ord('Z')
for i in range(num):
    for j in range(num):
        if i >= j:
            print(chr(val), end= " ")

            
        else:
            print(" ", end=" ")
    print()
    val -= 1
    if val < ord('A'): val = ord('Z')
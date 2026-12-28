# Assignemt 1 last one

num = int(input("Enter num: "))


'''1
Enter num: 4
D D D D 
  C C C 
    B B 
      A '''
# val = ord('A') + (num - 1)
# for i in range(num):
#     for j in range(num):
#         if i <= j:
#             print(chr(val), end= " ")

            
#         else:
#             print(" ", end=" ")
#     print()

#     val -= 1
#     if val < ord('A'): val = ord('Z')

'''2
Enter num: 4
D C B A 
  D C B 
    D C 
      D 
'''

# for i in range(num):
#     val = ord('A') + (num - 1)
#     for j in range(num):
#         if i <= j:
#             print(chr(val), end= " ")
#             val -= 1
#             if val < ord('A'): val = ord('Z')
            
#         else:
#             print(" ", end=" ")
#     print()


'''3
enter num: 4
Z Y X W
  Y X W
    X W
      W'''

# for i in range(num):
#     val = ord('Z') - i
#     for j in range(num):
#         if i <= j:
#             print(chr(val), end= " ")
#             val -= 1
#             if val < ord('A'): val = ord('Z')
            
#         else:
#             print(" ", end=" ")
#     print()

'''4
Enter num: 4
1       
  2     
    3   
      4 '''

# val = 1
# for i in range(num):
#     for j in range(num):
#         if i == j:
#             print(val, end= " ")
#             val += 1
#             if val > 9: val = 1            
#         else:
#             print(" ", end=" ")
#     print()


'''5
Enter num: 4
4       
  3     
    2   
      1 
'''
# val = num
# for i in range(num):
#     for j in range(num):
#         if i == j:
#             print(val, end= " ")
#             val -= 1
#             if val < 1: val = 9
#         else:
#             print(" ", end=" ")
#     print()

'''6
'''

# val = ord('A') 
# for i in range(num):
#     for j in range(num):
#         if i == j:
#             print(chr(val), end= " ")
#             val += 1
#             if val > ord('Z'): val = ord('A')
            
#         else:
#             print(" ", end=" ")
#     print()



'''7
Enter num: 4
D       
  C     
    B   
      A 
'''
# val = ord('A') + (num - 1)
# for i in range(num):
#     for j in range(num):
#         if i == j:
#             print(chr(val), end= " ")
            
            
#         else:
#             print(" ", end=" ")
#     print()
#     val -= 1
#     if val < ord('A'): val = ord('Z')

'''8'''

# val = ord('Z')
# for i in range(num):
#     for j in range(num):
#         if i == j:
#             print(chr(val), end= " ")
            
            
#         else:
#             print(" ", end=" ")
#     print()
#     val -= 1
#     if val < ord('A'): val = ord('Z')

val = 1
for i in range(num):
    for j in range(num):
        if i == j:
            if i%2 == 0:
                print(val, end= " ")
                val += 1
                if val > 9: val = 1
            else:
                print("*", end= " ")         
        else:
            print(" ", end=" ")
    print()
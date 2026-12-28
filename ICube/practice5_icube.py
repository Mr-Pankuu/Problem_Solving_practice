# Assignemnt 2 last page

num = int(input("Enter number: "))


'''1
Enter number: 4
      D 
    D C 
  D C B 
D C B A'''
# for i in range(num):
#     val = ord('A') + (num - 1)
#     for j in range(num):
#         if i+j >= num-1:
#             print(chr(val),end=" ")
#             val -= 1
#             if val < ord('A'): val = ord('Z')
#         else:
#             print(" ",end=" ")
#     print()

'''2
Enter number: 4
      Z 
    Z Y 
  Z Y X 
Z Y X W '''
# for i in range(num):
#     val = ord('Z') 
#     for j in range(num):
#         if i+j >= num-1:
#             print(chr(val),end=" ")
#             val -= 1
#             if val < ord('A'): val = ord('Z')
#         else:
#             print(" ",end=" ")
#     print()

'''3
Enter number: 4
      Z 
    Y Y 
  X X X 
W W W W '''
# val = ord('Z') 
# for i in range(num):
#     for j in range(num):
#         if i+j >= num-1:
#             print(chr(val),end=" ")

#         else:
#             print(" ",end=" ")
#     print()
#     val -= 1
#     if val < ord('A'): val = ord('Z')

'''4
Enter number: 4
      1 
    2 2 
  3 3 3 
4 4 4 4 '''
# val = 1 
# for i in range(num):
#     for j in range(num):
#         if i+j >= num-1:
#             print(val,end=" ")

#         else:
#             print(" ",end=" ")
#     print()
#     val += 1
#     if val > 9: val = 1


'''5
Enter number: 4
      1 
    1 2 
  1 2 3 
1 2 3 4 '''
# for i in range(num):
#     val = 1 
#     for j in range(num):
#         if i+j >= num-1:
#             print(val,end=" ")
#             val += 1
#             if val > 9: val = 1
#         else:
#             print(" ",end=" ")
#     print()

'''6
Enter number: 4
      4 
    3 3 
  2 2 2 
1 1 1 1 '''

# val = num
# for i in range(num):
#     for j in range(num):
#         if i+j >= num-1:
#             print(val,end=" ")
#         else:
#             print(" ",end=" ")
#     print()
#     val -= 1
#     if val < 1: val = 9

'''7
Enter number: 4
      4 
    4 3 
  4 3 2 
4 3 2 1 '''

# for i in range(num):
#     val = num
#     for j in range(num):
#         if i+j >= num-1:
#             print(val,end=" ")
#             val -= 1
#             if val < 1: val = 9
#         else:
#             print(" ",end=" ")
#     print()

'''8
Enter number: 4
1 1 1 1 
2 2 2   
3 3     
4   '''
# val = 1
# for i in range(num):
#     for j in range(num):
#         if i+j <= num-1:
#             print(val,end=" ")

#         else:
#             print(" ",end=" ")
#     print()
#     val += 1
#     if val > 9: val = 1


'''9
Enter number: 4
1 2 3 4 
1 2 3   
1 2     
1 '''
for i in range(num):
    val = 1
    for j in range(num):
        if i+j <= num-1:
            print(val,end=" ")
            val += 1
            if val > 9: val = 1
        else:
            print(" ",end=" ")
    print()

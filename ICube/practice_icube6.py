# Assignment 3- page 1 pyramids

num = int(input("Enter the number of rows: "))
# val = 1
# for i in range(num):
#     for j in range(num-1-i):
#         print(" ",end=" " )
#     for k in range(i+i+1):
#         print(val,end=" ")
#     print()
#     val += 1

'''Output 1
-----------------------------------------
Enter the number of rows: 5
        1 
      2 2 2 
    3 3 3 3 3 
  4 4 4 4 4 4 4 
5 5 5 5 5 5 5 5 5'''

# for i in range(num):
#     val = 1
#     for j in range(num-1-i):
#         print(" ",end=" " )
#     for k in range(i+i+1):
#         print(val,end=" ")
#         val += 1
#         if val > 9:
#             val = 1
#     print()

'''Output 2
-----------------------------------------
Enter the number of rows: 5
        1 
      1 2 3 
    1 2 3 4 5 
  1 2 3 4 5 6 7 
1 2 3 4 5 6 7 8 9 '''

# val = num
# for i in range(num):
#     for j in range(num-1-i):
#         print(" ",end=" " )
#     for k in range(i+i+1):
#         print(val,end=" ")

#     print()
#     val -= 1
#     if val < 1:
#         val = 9

'''Output 3
-----------------------------------------
Enter the number of rows: 4
      4 
    3 3 3 
  2 2 2 2 2 
1 1 1 1 1 1 1 '''

# for i in range(num):
#     val = num
#     for j in range(num-1-i):
#         print(" ",end=" " )
#     for k in range(i+i+1):
#         print(val,end=" ")
#         val -= 1
#         if val < 0:
#             val = num
#     print()

'''Output 4
-----------------------------------------
Enter the number of rows: 4
      4 
    4 3 2 
  4 3 2 1 0 
4 3 2 1 0 4 3 '''


# val = ord('A')
# for i in range(num):
#     for j in range(num-1-i):
#         print(" ",end=" " )
#     for k in range(i+i+1):
#         print(chr(val),end=" ")

#     print()
#     val += 1
#     if val > ord('Z'):
#         val = ord('A')

'''Output 5
-----------------------------------------
Enter the number of rows: 4
      A 
    B B B 
  C C C C C 
D D D D D D D '''

val = ord('A') + num - 1
for i in range(num):
    for j in range(num-1-i):
        print(" ",end=" " )
    for k in range(i+i+1):
        print(chr(val),end=" ")

    print()
    val -= 1
    if val < ord('A'):
        val = ord('Z')

'''Output 6
-----------------------------------------
Enter the number of rows: 4
      D 
    C C C 
  B B B B B 
A A A A A A A '''
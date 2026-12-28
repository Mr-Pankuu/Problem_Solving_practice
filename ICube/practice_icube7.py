# Assignement 3 - page 2 pyramids

num = int(input("Enter the number: "))


# val = 1
# for i in range(num):
#     for j in range(i):
#         print(" ",end=" " )
#     for k in range(2*num-1,i+i,-1):
#         print(val,end=" ")

#     print()
#     val += 1
#     if val >= num:
#         val = 1

'''Output 1
Enter the number: 4
1 1 1 1 1 1 1 
  2 2 2 2 2 
    3 3 3 
      1 
'''


# for i in range(num):
#     val = 1
#     for j in range(i):
#         print(" ",end=" " )
#     for k in range(2*num-1,i+i,-1):
#         print(val,end=" ")
#         val += 1
#         if val > 9:
#             val = 1
#     print()

'''Output 2
Enter the number: 4
1 2 3 4 5 6 7 
  1 2 3 4 5 
    1 2 3 
      1 '''


# val = ord('A') + num - 1
# for i in range(num):
#     for j in range(i):
#         print(" ",end=" " )
#     for k in range(2*num-1,i+i,-1):
#         print(chr(val),end=" ")

#     print()
#     val -= 1
#     if val < ord('A'):
#         val = ord('Z')

'''Output 3
Enter the number: 4
D D D D D D D 
  C C C C C 
    B B B 
      A 
'''

# val = ord('A')
# for i in range(num):
#     for j in range(num-1-i):
#         print(" ",end=" " )
#     for k in range(i+i+1):
#         print(chr(val),end=" ")
#         val += 1
#         if val > ord('Z'):
#             val = ord('A')
#     print()

'''Output 4
Enter the number: 4
      A 
    B C D 
  E F G H I 
J K L M N O P '''

val = 1
for i in range(num):
    for j in range(num-1-i):
        print(" ",end=" " )
    for k in range(i+i+1):
        print(val,end=" ")
        val += 1
        if val > 9:
            val = 1
    print()

'''Output 5
Enter the number: 4
      1 
    2 3 4 
  5 6 7 8 9 
1 2 3 4 5 6 7'''

# val = ord('Z')
# for i in range(num):
#     for j in range(i):
#         print(" ",end=" " )
#     for k in range(2*num-1,i+i,-1):
#         print(chr(val),end=" ")
#         val -= 1
#         if val < ord('A'):
#             val = ord('Z')
#     print()

'''Output 6
Enter number: 4
Z Y X W V U T 
  S R Q P O 
    N M L 
      K '''
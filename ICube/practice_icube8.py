# Assignement 3 last page
num = int(input("Enter Number: "))


# check = True
# val = 1
# for i in range(num):
#     for j in range(num-1-i):
#         print(" ",end=" " )
#     for k in range(i+i+1):
#         if i%2==0:
#             print(val,end=" ")


#         else:
#             print("*", end=" ")
#     print()
#     if i%2==0:
#         val += 1
#         if val > 9:
#             val = 1

'''Output 1
Enter Number: 4
      1 
    * * * 
  2 2 2 2 2 
* * * * * * * '''

# check = True
# val = 1
# for i in range(num):
#     for j in range(num-1-i):
#         print(" ",end=" " )
#     for k in range(i+i+1):
#         if check == True:
#             print(val,end=" ")

#             check = False

#         else:
#             print("*", end=" ")
#             check = True
#     print()
#     val += 1
#     if val > 9:
#         val = 1


'''Output 2
Enter Number: 4
      1 
    * 2 * 
  3 * 3 * 3 
* 4 * 4 * 4 * '''

# check = True
# val = 1
# for i in range(num):
#     char = ord('A')
#     for j in range(num-1-i):
#         print(" ",end=" " )
#     for k in range(i+i+1):
#         if i%2==0:
#             print(val,end=" ")

#         else:
#             print(chr(char), end=" ")
#             char += 1
#             if char > ord('Z'): char = ord('A')

#     print()
#     if i%2==0:
#         val += 1
#         if val > 9:
#             val = 1

'''Output 3
Enter Number: 4
      1 
    A B C 
  2 2 2 2 2 
A B C D E F G 
'''

# for i in range(num):
#     val = ord('A')
#     for j in range(i):
#         print(" ",end=" " )
#     for k in range(2*num - 1, i+i, -1):    
#         print(chr(val),end=" ")
#         val += 1

#     print()

'''Output 4
Enter Number: 4
A B C D E F G 
  A B C D E 
    A B C 
      A '''


# val = 1
# check = True
# for i in range(num):
#     for j in range(i):
#         print(" ",end=" " )
#     for k in range(2*num - 1, i+i, -1): 
#         if check == True:   
#             print(val,end=" ")
#             val += 1
#             check = False
#         else:
#             print("*", end=" ")
#             check = True
#     print()


'''Output 5
Enter Number: 4
1 * 2 * 3 * 4 
  * 5 * 6 * 
    7 * 8 
      * '''


val = ord('A')
for i in range(num):
    for j in range(i):
        print(" ",end=" " )
    for k in range(2*num - 1, i+i, -1):    
        print(chr(val),end=" ")

    print()
    val += 1
    if val > ord('Z'):
        val = ord('A')

'''Output 6
Enter Number: 4
A A A A A A A 
  B B B B B 
    C C C 
      D '''
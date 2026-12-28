num = int(input("Enter number: "))


# str = 1
# spc = num - 1

# for i in range(num):
#     for j in range(spc):
#         print(" ",end=" " )
#     for k in range(str):
#         print("*",end=" ")
#     print()
#     spc -= 1
#     str += 2 

'''Output
-----------------------------------------
Enter number: 5
        * 
      * * * 
    * * * * * 
  * * * * * * * 
* * * * * * * * * '''
# Another way: No need of temporary variables

# for i in range(num):
#     for j in range(num-1-i):
#         print(" ",end=" " )
#     for k in range(i+i+1):
#         print("*",end=" ")
#     print()
#     spc -= 1
#     str += 2 

'''Output
-----------------------------------------
Enter number: 5
        * 
      * * * 
    * * * * * 
  * * * * * * * 
* * * * * * * * * '''

# str = 2 * num - 1 # To getting the * numbers
# spc = 0 # To get the numbers of blank space

# for i in range(num):
#     for j in range(spc):
#         print(" ",end=" " )
#     for k in range(str):
#         print("*",end=" ")
#     print()
#     spc += 1
#     str -= 2

'''Output:
----------------------------------------
Enter number: 4
* * * * * * * 
  * * * * * 
    * * * 
      * '''

# Another way for this: Not using vars and using i 

for i in range(num):
    for j in range(i): # initaily i = 0 and increasing by 1
        print(" ",end=" " )
    for k in range(2*num-1 - i - i):
        print("*",end=" ")
    print()

'''Output:
-----------------------------------------
Enter number: 4
* * * * * * * 
  * * * * * 
    * * * 
      * '''
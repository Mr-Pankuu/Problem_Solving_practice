# For a square

num = int(input("Enter Num: "))
# previously

# for i in range(num):
#     for j in range(num):
#         print("*", end=" ")
#     print()

# Now 
# for i in range(num):
#     print("* " * num)

'''Output
------------------------------------------
Enter Num: 4
* * * * 
* * * * 
* * * * 
* * * * '''

# for numbers

# for i in range(1, num+1):
#     print(((str(i))+' ')* num)

'''Output:
-----------------------------------------
Enter Num: 4
1 1 1 1 
2 2 2 2 
3 3 3 3 
4 4 4 4 '''

# for i in range(1, num+1):
#     print("* "* i)

'''Output
----------------------------------------
* 
* * 
* * * 
* * * *'''

# for i in range(num,0,-1):
#     print("* "* i)

'''Output:
----------------------------------------
Enter Num: 4
* * * * 
* * * 
* * 
* '''

# for i in range(1, num+1):
#     print("  "* (num - i) + "* " * i)

'''Output
-----------------------------------------
Enter Num: 4
      * 
    * * 
  * * * 
* * * *'''

# for i in range(num, 0, -1):
#     print("  "* (num - i) + "* " * i)

'''Output
-----------------------------------------
Enter Num: 4
* * * * 
  * * * 
    * * 
      *
'''

# for i in range(num-1, -num, -1):
#     print("* "*(num-abs(i)))

'''Output
----------------------------------------
* 
* * 
* * * 
* * * * 
* * * * * 
* * * * 
* * * 
* * 
* '''

# Another way to print the below pattern
for i in range(num - 1, -num, -1):
    for j in range(abs(i)):
      print("  ", end=" ")
    for k in range(num-abs(i)):
      print("* ", end=" ")
    print()



# for i in range(num-1, -num, -1):
#     print("  "*(abs(i))+"* "*(num-abs(i)))

'''Output:
-----------------------------------------
Enter Num: 4
      * 
    * * 
  * * * 
* * * * 
  * * * 
    * * 
      * '''

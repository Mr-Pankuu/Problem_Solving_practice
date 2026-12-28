# For star pattern programs of Triangles
''' when 
*
**
*** use this i>=j'''

num = int(input("Enter a number: "))
'''
for i in range(num):
    for j in range(num):
        if i>=j:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
'''
''' i<=j
* * * * * 
  * * * * 
    * * * 
      * * 
        * '''

'''
for i in range(num):
    for j in range(num):
        if i<=j:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

'''
'''i==j condition
*         
  *       
    *     
      *   
        * '''

'''
for i in range(num):
    for j in range(num):
        if i==j:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
'''

''' if i+j >= num-1:

        * 
      * * 
    * * * 
  * * * * '''
'''
for i in range(num):
    for j in range(num):
        if i+j >= num-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print() '''


''' if i+j <= num-1:

* * * * * 
* * * *   
* * *     
* *       
* '''
for i in range(num):
    for j in range(num):
        if i+j <= num-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()


# for i in range(num):
#     for j in range(num):
#         if i+j == num-1:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

'''
output
      * 
    *   
  *     
* '''





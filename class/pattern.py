n = int(input("enter n "))

# for i in range(n):
#     for j in range(n-1-i):
#         print(" ",end=" ")
#     for k in range(i+1):
#         print("*  ",end=" ")

#     print()

# for i in range(n):
#     print(" "* (n-1-i), "*   "*(i+1))
'''Output
enter n 3
    *   
  *   *   
*   *   * '''
# val = ord('A')
# for i in range(n):
#     for j in range(n-1-i):
#         print(" ",end=" ")
#     for k in range(i+1):
#         print(chr(val),end="   ")
#         val += 1

#     print()

'''Output
enter n 3
    A   
  B   C   
D   E   F '''

# val = ord('A')
# for i in range(n):
#     for j in range(n-1-i):
#         print(" ",end=" ")
#     for k in range(i+1):
#         print(chr(val),end="   ")

#     print()
#     val += 1

'''Output
enter n 3
    A   
  B   B   
C   C   C '''

# val = ord('A') + n - 1
# for i in range(n):
#     for j in range(n-1-i):
#         print(" ",end=" ")
#     for k in range(i+1):
#         print(chr(val),end="   ")

#     print()
#     val -= 1


'''Output
enter n 3
    C   
  B   B   
A   A   A '''

# for i in range(n):
#     for j in range(n):
#       if i==0 or i==n-1 or j==0 or j==n-1 or i==j or i+j==n-1:
#         print("*", end=" ")
#       else:
#         print(" ",end=" ")  
#     print()  

'''Output
enter n 5
* * * * * 
* *   * * 
*   *   * 
* *   * * 
* * * * * '''

# for i in range(n):
#     for j in range(n):
#       if i==0 or i==n-1 or j==0 or j==n-1 or (i==j and i+j==n-1):
#         print("*", end=" ")
#       else:
#         print(" ",end=" ")  
#     print()  

'''Output
enter n 5
* * * * * 
*       * 
*   *   * 
*       * 
* * * * *'''

# for i in range(n):
#     for j in range((2*n) - 1):
#       if i==n-1 or i+j==n-1 or j-i==n-1:
#         print("*", end=" ")
#       else:
#         print(" ",end=" ")  
#     print()  

'''Output
enter n 4
      *       
    *   *     
  *       *   
* * * * * * * '''


# for i in range(n):
#     for j in range((2*n) - 1):
#       if i==0 or i==j or i+j==2*n-2:
#         print("*", end=" ")
#       else:
#         print(" ",end=" ")  
#     print() 

'''Output
enter n 5
* * * * * * * * * 
  *           *   
    *       *     
      *   *       
        *   '''

# for i in range(2*n-1):
#     for j in range(n):
#       if j==0 or i==j or i+j == 2*n-2:
#         print("*", end=" ")
#       else:
#         print(" ",end=" ")  
#     print() 



for i in range(2*n-1):
    for j in range(n):
      if j==0 or i==j or i+j == 2*n-2:
        print("*", end=" ")
      else:
        print(" ",end=" ")  
    print()

'''Output
enter n 5
*         
* *       
*   *     
*     *   
*       * 
*     *   
*   *     
* *       
* '''
# try for other side
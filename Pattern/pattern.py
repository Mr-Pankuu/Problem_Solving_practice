'''Pattern programming is used to built/print patterns'''

# print('*')

row = int(input("Enter the numbers of row: "))
colum = int(input("Enter the numbers of colum: "))


# Here using these to get a good box like square and rectangle
'''for i in range(row):
    for j in range(colum):
        print("*",end=" ")
    print()'''

'''
val = 1 
# for numbers in increament order and getting the rows as same number and colum increased by 1
for i in range(row):
    for j in range(colum):
        print(val,end=" ")
    print()
    val+=1
    if val>9:
        val = 1'''

'''
for like 1 2 3 4
         1 2 3 4
         1 2 3 4'''
'''
for i in range(row):
    val = 1
    for j in range(colum):
        print(val,end=" ")
        val+=1
        # if val>9:  # It's for the repeatation of the 1 to 9 only
        #     val = 1
    print() '''



'''To get pattern like this 
1 2 3 4
5 6 7 8
9 1 2 3'''

'''
val =1 
for i in range(row):
    for j in range(colum):
        print(val,end=" ")
        val+=1
        if val>9:  # It's for the repeatation of the 1 to 9 only
            val = 1
    print()'''



'''To get like this pattern
9 8 7 6
6 5 4 3
2 1 9 8'''

'''
val = 9
for i in range(row):
    for j in range(colum):
        print(val,end=" ")
        val -= 1
        if val == 0:  # It's for the repeatation of the 1 to 9 only
            val = 9
    print()'''



'''When we want to make pattern like this
4 4 4 4
3 3 3 3
2 2 2 2
1 1 1 1
'''

'''
val = row

if val>9:
    val = 9
for i in range(row):
    for j in range(colum):
        print(val,end=" ")
        
    print()
    val -= 1
    if val<1:
        val=9
    '''

# for i in range(row):
#     val = colum
#     for j in range(colum):
#         if val>9:
#             val = 9
#         print(val,end=" ")
#         val -= 1
#         if val<1:
#             val=9
        
#     print()
val = 9
for i in range(row):
    for j in range(colum):
        print(val,end = ' ')
        
    print()
    val -= 1
    if val < 1: val = 9
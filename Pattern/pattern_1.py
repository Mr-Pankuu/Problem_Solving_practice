'''This programs is for alphabatics characters patterns'''
row = int(input("Enter rows: "))
colum = int(input("Enter colum: "))


'''To print like : WHEN ROW AND COLUM VALUE IS 4 4,
A A A A A
B B B B B
C C C C C
D D D D D'''

'''
val = ord('A')
for i in range(row):
    for j in range(colum):
        print(chr(val),end=" ")
    print()
    val += 1
    if val > ord('Z'): # Condition checking if value crossed Z then reasigning A foro getting this 
        val = ord('A')'''


'''' To print the :
A B C
A B C
A B C'''

'''
for i in range(row):
    val = ord('A')

    for j in range(colum):
        print(chr(val),end=" ")
        val += 1
        if val > ord('Z'): # Condition checking if value crossed Z then reasigning A foro getting this 
            val = ord('A')
    print()'''



'''To print like this:
A B C D 
E F G H 
I J K L 
M N O P'''

'''
val = ord('A')
for i in range(row):

    for j in range(colum):
        print(chr(val),end=" ")
        val += 1
        if val > ord('Z'): # Condition checking if value crossed Z then reasigning A foro getting this 
            val = ord('A')
    print()'''


'''To print like this
D D D D 
C C C C 
B B B B 
A A A A '''

'''
val = ord('A')+ (row - 1)
if val > ord('Z'): # Condition checking if value crossed Z then reasigning A foro getting this 
    val = ord('Z')
for i in range(row):
    
    for j in range(colum):
        print(chr(val),end=" ")
    print()
    val -= 1
    if val < ord('A'):
        val = ord('Z')'''
    

'''To print like this
D C B A 
Z Y X W 
V U T S 
R Q P O '''

'''
val = ord('A')+ (row - 1)
for i in range(row):

    for j in range(colum):
        print(chr(val),end=" ")
        val -= 1
    print()
    # if val > ord('Z'): # Condition checking if value crossed Z then reasigning A foro getting this 
    #     val = ord('A')
    if val < ord('A'):
        val = ord('Z')'''

'''To display this when row is 5 and colum is 4
1 1 1 1 
* * * * 
2 2 2 2 
* * * * 
3 3 3 3 
'''
'''
val = 1 

for i in range(row):
    for j in range(colum):
        if i%2==0:
            print(val,end=" ")
        else:
            print("*", end=" ")
    print()
    if i%2==0:
        val += 1 '''

'''For this 
1 * 2 * 3 
1 * 2 * 3 
1 * 2 * 3 
1 * 2 * 3 '''
# for i in range(row):
#     val = 1
#     for j in range(colum):
#         if j%2==0:
#             print(val,end=" ")
#             val += 1
#         else:
#             print("*", end=" ")
#     print()


''' Assignement: To print the pattern like this when row is 4 and colum is 5
1 * 2 * 3
* 4 * 5 *
6 * 7 * 8
* 9 * 1 *'''

'''
val = 1
for i in range(row):
    for j in range(colum):
        if (i+j)%2==0:
            print(val,end=" ")
            val += 1
            if val > 9:
                val = 1
        else:
            print("*", end=" ")
    print()'''

val = 1
p = True
for i in range(row):
    for j in range(colum):
        if p:
            print(val,end=' ')
            val += 1
            if val>9: val = 1
            p = False

        else:
            print("*",end=" ")
            p = True

    print()

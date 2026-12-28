'''List based programs:'''

'''eg. n = 5
i/p= 3 4 8 7 3
o/p = 25'''

# n = int(input("Enter n: "))
# l1 = list(map(int, input("Enter elements: ").split()))
# add = 0
# for i in l1:
#     add+=i
# print(add)
'''Output:
Enter n: 5
Enter elements: 3 4 8 7 3
25'''

'''Addition of all even and all odd'''

# n = int(input("Enter n: "))
# l1 = list(map(int, input("Enter elements: ").split()))
# add1,add2 = 0,0
# for i in l1:
#     if i%2==0:
#         add1+=i
#     else:
#         add2+=i
# print(add1,add2)


'''THis is getting the addition using instance method instead of conditions'''
# l1= [3,4.5, 'don', 1+2j,4]
# res = 0
# for i in l1:
#     if isinstance(i,(int,float)): # isinstance(value, class_name/tuple(classname, classname))
#         res+=i
# print(res)

'''Output
11.5'''

# l1 = [10,3,5,0,2,0,5,0]
# zero,even,odd = 0,0,0
# for i in l1:
#     if i==0:
#         zero +=1
#     elif i%2==0:
#         even+=1
#     else:
#         odd+=1
# print(f"Total numbers counts are:\nZero's: {zero}\nEven's: {even}\nOdd's: {odd}")

'''Output
Total numbers counts are:
Zero's: 3
Even's: 2
Odd's: 3'''

'''To getting the max value of the list:-'''
# l1 = [56,200,3,-4,-23,700,45]
# maxim = 0
# if len(l1)> 0:
#     maxm = l1[0]
#     for i in l1:
#         if i>maxm:
#             maxm = i
# print(maxm)

'''Output
700'''

# l1 = [56,200,3,-4,-23,700,45]
# minim = 0
# if len(l1)> 0:
#     minim = l1[0]
#     for i in l1:
#         if i<minim:
#             minim = i
# print(minim)

'''Output:
-23'''

'''Reverse values:-'''
l1 = [12,35,56,78,90]
# print(l1[::-1])


#Using loop
# res = []
# for i in range(len(l1)-1,-1,-1):
#     res.append(l1[i])

# print(res)

# using one of best way using swapping
start = 0
end = len(l1)-1
while start<end:
    l1[start],l1[end] = l1[end],l1[start]
    start+=1
    end-=1
print(l1)
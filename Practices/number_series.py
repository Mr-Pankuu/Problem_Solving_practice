# input_list = [1,2,3,1,2,42,1,7,7,10]
# count = 0
# index = 0
# for val in range(len(input_list)):
#     if count <= input_list.count(input_list[val]):
#         count = input_list.count(input_list[val])
#         index = val
# print(f"The number most occured is {input_list[index]}")
    



'''Using dictionary'''
input_list = [1,2,3,1,2,42,1,7,7,10]
# dictionary = {}.fromkeys(input_list,0)
# for i in input_list:
#     dictionary[i] = dictionary[i]+1
# print(dictionary)

'''nother way'''
maxi = [0,0]
result = {}
for val in input_list:
    result[val] = input_list.count(val)
    if result[val] > maxi[1]:
        maxi[0] = val
        maxi[1] = result[val]
print(f"The most occured value is {maxi[0]} and came {maxi[1]} times." )
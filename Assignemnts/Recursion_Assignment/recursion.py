'''Assignments :
1. Reverse digit
2. Decimal to hexa and hexa to dec
3. Fibonacci series
4. Binary series
5. Sum of n Numbers'''

# reverse_digit = int(input("Enter a number to reverse: "))
# rev = 0
# n = reverse_digit
# print("Outer loop")
# while  n != 0:
#     rem = n%10
#     rev = (10*rev) + rem
#     # print("Reverse:" , rev)
#     n = n//10
#     # print("Numbers: ",n)
# print(rev)


def reverse(n: int, rev=0):
    # print("adfasdfasf")
    if n != 0:
        rem = n%10
        # print("adfad")

        rev = (10*rev) + rem
        return reverse(n//10, rev)
    else:
        return rev

reverse_obj = reverse(1234)
print(reverse_obj)
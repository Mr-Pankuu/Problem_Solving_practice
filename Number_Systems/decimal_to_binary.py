n = int(input("Enter n: "))
# bin = 0
# p = 1
# while n>0:
#     rem = n%2
#     bin = bin + rem * p
#     n//=2
#     p*=10

# print(bin)

res = ""
while n>0:
    rem = n%2
    n//=2
    res = str(rem)+res
print(res)

'''Greatest common divisor/ Highest common factor'''
# n = int(input("Enter first digit"))
# n2 = int(input("Enter second digit"))
# gcd = 1
# count = 1
# for i in range(2,min(n,n2)+1):
#     if n%i == 0 and i<= n2:
#         gcd=i
#         count += 1
# print(gcd)     


a = int(input("Enter first digit: "))
b = int(input("Enter second digit: "))

while b!= 0:
    a,b = b,a%b
print(a)
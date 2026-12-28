n = int(input("Enter n: "))
decimal = 0
p = 1
while n>0:
    rem = n%10
    decimal = decimal + rem * p
    n//=10
    p*=2

print(decimal)

# 1010, 101, 10 1
# 1. decimal= 0 1 0 1 p 1 =1, 2, 4, 8, 16

# 111 
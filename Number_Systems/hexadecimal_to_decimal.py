n = (input("Enter n: "))
decimal = 0
hex_value = "0123456789ABCDEF"
while n>0:
    rem = n%10
    decimal = hex_value[rem] * decimal
    n//=10


print(decimal)
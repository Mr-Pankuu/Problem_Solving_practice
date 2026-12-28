n = int(input("Enter n: "))
hex = ""
hex_value = "0123456789ABCDEF"
while n>0:
    rem = n%16
    hex = hex_value[rem] + hex
    n//=16

print(hex)
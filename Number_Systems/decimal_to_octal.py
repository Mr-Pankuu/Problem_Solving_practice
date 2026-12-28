n = int(input("Enter n: "))
octal = 0
p = 1
while n>0:
    rem = n%8
    octal = octal + rem * p
    n//=8
    p*=10

print(octal)
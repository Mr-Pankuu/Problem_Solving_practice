n = int(input("Enter n: "))
octal = 0
p = 1
while n>0:
    rem = n%10
    octal = octal + rem * p
    n//=10
    p*=8

print(octal)
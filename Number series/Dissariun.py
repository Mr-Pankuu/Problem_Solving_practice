n = int(input("Enter n: "))
out = n
sum = 0 
product = 1
square = 0
p = len(str(n))
while n>0:
    sum+= (n%10) **p
    n//=10
    p-=1

if sum%out==0:
    print("Dissariun number")

else:
    print("Not dissariun number")
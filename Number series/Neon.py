n = int(input("Enter n: "))
out = n
sum = 0 
product = 1

while n>0:
    sum+= n%10
    n//=10

if sum**2%out==0:
    print("Neon number")

else:
    print("Not Neon number")
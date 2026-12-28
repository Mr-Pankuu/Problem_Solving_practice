n = int(input("Enter n:"))
out = n
sum = 0 
product = 1

while n>0:
    sum+= n%10
    product *= n%10
    n//=10

if sum == product: 
    print(f"{out} is a spy number")
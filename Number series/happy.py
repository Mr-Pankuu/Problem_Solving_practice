n = int(input("enter n:"))
sum = 0
while len(str(n))>1:
    sum = 0
    while n > 0:
        sum+= (n%10)**2
        n//=10 
    n=sum

if sum == 1:
    print("Happy number")

else:
    print("Not a Happy number")

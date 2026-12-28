n = int(input("Enter n: "))
out = n
sum = 0 
product = 1

while n>0:
    sum+= n%10
    n//=10

if out%sum==0:
    print(out," is Harshads number")

else: 
    print("Not Harshads number")
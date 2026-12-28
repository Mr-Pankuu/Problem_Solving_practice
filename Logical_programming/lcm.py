n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))
lcm = None
i = max(n1,n2)
while True:
    if i%n1==0 and i%n2==0:
        print(i)
        break
    i+=max(n1,n2)


        

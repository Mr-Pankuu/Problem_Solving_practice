num = int(input("Enter n: "))

sum = 0
for i in range(1, (num//2)+1):
    if num%i==0:
        sum+=i
        print(i)
    i += 1

if sum == num: print(f"{num} Perfect number")

else: print(f"{num} is not a perfect number")
# Pascal triangle

import math
n = int(input("Enter n: "))
for i in range(n):
    for j in range(n-1-i):
        print(" ",end=" ")
    for k in range(i+1):
        print(math.comb(i,k),end="   ")
    print()

# Assignement get these without using math library


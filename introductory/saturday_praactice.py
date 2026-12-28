n= int(input("Enter n: "))

for i in range(n):
    val = ord('A')
    for j in range(n):
        if (i+j) <= n-1:
            print(chr(val), end=" ")
            val += 1
            if val > ord('Z'):
                val = ord('A')
        else:
            print(" ", end=" ")
    print()
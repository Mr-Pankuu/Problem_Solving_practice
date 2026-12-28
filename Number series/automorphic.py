n = int(input("enter n:"))

if str(n**2).endswith(str(n)):
    print(f"{n} is automorphic number")

else:
    print(f"{n} is not automorphic number")

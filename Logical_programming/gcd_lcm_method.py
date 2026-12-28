

class Mathematics:

    def gcd(self,a,b):
        while b!= 0:
            a,b = b,a%b
        return a

    def lcm(self,a,b):
        lcm = None
        i = max(a,b)
        while True:
            if i%a==0 and i%b==0:
                return i
                break
            i+=max(a,b)

obj = Mathematics()

a = int(input("Enter first digit: "))
b = int(input("Enter second digit: "))
n1 = obj.gcd(a,b)
n2 = obj.lcm(a,b)
print(n1 * n2 )
print(a*b)
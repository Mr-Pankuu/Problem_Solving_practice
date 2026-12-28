#This is the progeram of swapping three numbers

a = int(input("a: "))
b = int(input("b: "))
c = int(input("c: "))

print(f'Before swap\n a:{a}\tb:{b}\tc:{c}')

d=0

'''logic 1 using temporary variable
d=a
a=c
c=b
b=d

print(f'After swap\n a:{a}\tb:{b}\tc:{c}')

#logic 2 Using unpacking'''
a,b,c=c,a,b

print(f'After swap\n a:{a}\tb:{b}\tc:{c}')

'''Logic 3 using the + -
a=a+b+c
b= a-(b+c)
c= a-(b+c) 
a= a-(b+c)  
  
print(f'After swap\n a:{a}\tb:{b}\tc:{c}')'''

''' Logic 4 using multiplication and floor division

a=a*b*c
b=a//(b*c)
c=a//(b*c)
a=a//(b*c)
print(f'After swap\n a:{a}\tb:{b}\tc:{c}')'''

''' Logic 5 using bitwise operator
a=a^b^c
b=a^b^c
c=a^b^c
a=a^b^c

print(f'After swap\n a:{a}\tb:{b}\tc:{c}')'''


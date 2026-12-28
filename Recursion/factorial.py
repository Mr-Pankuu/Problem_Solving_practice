def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

# print(factorial(5))  # Output: 120

def num_of_digits(n):
    if n == 0:
        return 0
    return 1 + num_of_digits(n // 10)

# print(num_of_digits(5))


def total_digits(n):
    if n == 0:
        return 0
    return 1 + total_digits(n // 10)

# print(total_digits(10243))  # Output: 5


def sum_of_digit(n):
    if n == 0:
        return 0
    return n % 10 + sum_of_digit(n//10)
# print(sum_of_digit(10243))  # Output: 10

'''Assignments 

1. Decimal to hexa and hexa to dec
2. Reverse digit
3. Fibonacci
4. Binary
5. Sum of n Numbers'''


def c_error(n):
    if n>0:
        print(n,end= " ")
        c_error(n+1)
    return 1

print(c_error(4))
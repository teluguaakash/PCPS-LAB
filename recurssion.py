# 1. Factorial using Recursion
def factorial_rec(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial_rec(n - 1)


# 2. Fibonacci using Recursion
def fibonacci_rec(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    return fibonacci_rec(n - 1) + fibonacci_rec(n - 2)


# 3. Power using Recursion
def power_rec(a, n):
    if n == 0:
        return 1
    return a * power_rec(a, n - 1)


# 4. Sum of Digits using Recursion
def sum_digits_rec(n):
    if n == 0:
        return 0
    return (n % 10) + sum_digits_rec(n // 10)


# 5. Factorial using Iteration
def factorial_iter(n):
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
    return fact


# 6. Fibonacci using Iteration
def fibonacci_iter(n):
    a, b = 0, 1
    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b
    print()


# 7. Power using Iteration
def power_iter(a, n):
    result = 1
    for i in range(n):
        result = result * a
    return result


# 8. Sum of Digits using Iteration
def sum_digits_iter(n):
    total = 0
    while n > 0:
        total = total + (n % 10)
        n = n // 10
    return total


# Main Program
n = 5

print("Factorial using Recursion:", factorial_rec(n))
print("Factorial using Iteration:", factorial_iter(n))

print("\nFibonacci using Recursion:")
for i in range(7):
    print(fibonacci_rec(i), end=" ")

print("\nFibonacci using Iteration:")
fibonacci_iter(7)

print("Power using Recursion:", power_rec(2, 4))
print("Power using Iteration:", power_iter(2, 4))

print("Sum of Digits using Recursion:", sum_digits_rec(1234))
print("Sum of Digits using Iteration:", sum_digits_iter(1234))
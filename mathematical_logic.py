
# 1. Sum of Digits
n = int(input("Enter a number: "))
temp = n
s = 0

while temp > 0:
    s += temp % 10
    temp //= 10

print("Sum of digits:", s)


# 2. Reverse of a Number
n = int(input("\nEnter a number: "))
temp = n
rev = 0

while temp > 0:
    digit = temp % 10
    rev = rev * 10 + digit
    temp //= 10

print("Reverse:", rev)


# 3. Check Palindrome Number
n = int(input("\nEnter a number: "))
temp = n
rev = 0

while temp > 0:
    digit = temp % 10
    rev = rev * 10 + digit
    temp //= 10

if n == rev:
    print("Palindrome number")
else:
    print("Not a palindrome number")


# 4. Check Armstrong Number
n = int(input("\nEnter a number: "))
temp = n
s = 0
digits = len(str(n))

while temp > 0:
    digit = temp % 10
    s += digit ** digits
    temp //= 10

if n == s:
    print("Armstrong number")
else:
    print("Not an Armstrong number")


# 5. Prime Numbers in a Range
start = int(input("\nEnter starting number: "))
end = int(input("Enter ending number: "))

print("Prime numbers:")

for n in range(start, end + 1):
    if n > 1:
        for i in range(2, n):
            if n % i == 0:
                break
        else:
            print(n, end=" ")

print()


# 6. GCD of Two Numbers
a = int(input("\nEnter first number: "))
b = int(input("Enter second number: "))

x, y = a, b

while y != 0:
    x, y = y, x % y

print("GCD:", abs(x))


# 7. Fibonacci Series
n = int(input("\nEnter number of terms: "))

a = 0
b = 1

print("Fibonacci series:")

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b

print()

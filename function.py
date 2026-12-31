# 1. Temperature Conversion
def temperature(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit


# 2. Largest of Three Numbers
def largest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c


# 3. Simple Interest
def simple_interest(p, r=5, t=2):
    si = (p * r * t) / 100
    return si


# 4. Calculator Functions
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Division by zero is not possible"
    return a / b


# Main Menu
while True:
    print("\n----- MAIN MENU -----")
    print("1. Temperature Conversion")
    print("2. Largest of Three Numbers")
    print("3. Simple Interest")
    print("4. Addition")
    print("5. Subtraction")
    print("6. Multiplication")
    print("7. Division")
    print("8. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        c = float(input("Enter temperature in Celsius: "))
        print("Fahrenheit =", temperature(c))

    elif choice == 2:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        c = float(input("Enter third number: "))
        print("Largest number =", largest(a, b, c))

    elif choice == 3:
        p = float(input("Enter principal amount: "))
        r = float(input("Enter rate of interest: "))
        t = float(input("Enter time: "))
        print("Simple Interest =", simple_interest(p, r, t))

    elif choice == 4:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        print("Addition =", add(a, b))

    elif choice == 5:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        print("Subtraction =", subtract(a, b))

    elif choice == 6:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        print("Multiplication =", multiply(a, b))

    elif choice == 7:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        print("Division =", divide(a, b))

    elif choice == 8:
        print("Program Ended.")
        break

    else:
        print("Invalid Choice! Try Again.")
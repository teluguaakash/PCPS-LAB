
# ==================================
# 1. BASIC CALCULATOR
# ==================================

print("\n--- BASIC CALCULATOR ---")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter your choice: "))

if choice == 1:
    print("Result:", num1 + num2)
elif choice == 2:
    print("Result:", num1 - num2)
elif choice == 3:
    print("Result:", num1 * num2)
elif choice == 4:
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Division by zero is not allowed")
else:
    print("Invalid choice")


# ==================================
# 2. GRADE CLASSIFIER
# ==================================

print("\n--- GRADE CLASSIFIER ---")

marks = int(input("Enter student marks: "))

if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 70:
    print("Grade C")
elif marks >= 60:
    print("Grade D")
else:
    print("Grade F")


# ==================================
# 3. EVEN OR ODD CHECKER
# ==================================

print("\n--- EVEN OR ODD ---")

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("The number is Even")
else:
    print("The number is Odd")


# ==================================
# 4. MULTIPLICATION TABLE
# ==================================

print("\n--- MULTIPLICATION TABLE ---")

num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)


# ==================================
# 5. SUM OF N NUMBERS (FOR LOOP)
# ==================================

print("\n--- SUM USING FOR LOOP ---")

n = int(input("Enter a number: "))

total = 0

for i in range(1, n + 1):
    total = total + i

print("Sum =", total)


# ==================================
# 6. SUM OF N NUMBERS (WHILE LOOP)
# ==================================

print("\n--- SUM USING WHILE LOOP ---")

n = int(input("Enter a number: "))

i = 1
total = 0

while i <= n:
    total = total + i
    i = i + 1

print("Sum =", total)


# ==================================
# END OF ALL PROGRAMS
# ==================================

print("\nAll programs executed successfully!")

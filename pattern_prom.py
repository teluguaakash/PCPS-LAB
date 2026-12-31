# 1. Right-Angled Star Pattern
print("1. Right-Angled Star Pattern")

n = 5
for i in range(1, n + 1):
    for j in range(i):
        print("*", end="")
    print()


# 2. Inverted Right-Angled Star Pattern
print("\n2. Inverted Right-Angled Star Pattern")

for i in range(n, 0, -1):
    for j in range(i):
        print("*", end="")
    print()


# 3. Pyramid Star Pattern
print("\n3. Pyramid Star Pattern")

for i in range(1, n + 1):
    for j in range(n - i):
        print(" ", end="")
    for k in range(2 * i - 1):
        print("*", end="")
    print()


# 4. Inverted Pyramid Star Pattern
print("\n4. Inverted Pyramid Star Pattern")

for i in range(n, 0, -1):
    for j in range(n - i):
        print(" ", end="")
    for k in range(2 * i - 1):
        print("*", end="")
    print()


# 5. Number Pattern
print("\n5. Number Pattern")

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end="")
    print()


# 6. Repeated Number Pattern
print("\n6. Repeated Number Pattern")

for i in range(1, n + 1):
    for j in range(i):
        print(i, end="")
    print()


# 7. Floyd's Triangle
print("\n7. Floyd's Triangle")

num = 1
for i in range(1, n + 1):
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()


# 8. 0-1 Number Pattern
print("\n8. 0-1 Number Pattern")

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print((i + j) % 2, end="")
    print()
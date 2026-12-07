x1 = float(input("Enter x1: "))
y1 = float(input("Enter y1: "))
x2 = float(input("Enter x2: "))
y2 = float(input("Enter y2: "))
dx = x2 - x1
dy = y2 - y1
print("dx =", dx)
print("dy =", dy)


age = int(input("Enter your age: "))

if age >= 18:
    print("Eligible")
else:
    print("Not Eligible")

x = float(input("Enter x: "))
y = float(input("Enter y: "))

if x == 0 and y == 0:
    print("Origin")
elif x == 0:
    print("Y-axis")
elif y == 0:
    print("X-axis")
elif x > 0 and y > 0:
    print("First Quadrant")
elif x < 0 and y > 0:
    print("Second Quadrant")
elif x < 0 and y < 0:
    print("Third Quadrant")
else:
    print("Fourth Quadrant")


n = int(input("Enter a number: "))

for i in range(1, 11):
    print(n, "x", i, "=", n * i)


n = int(input("Enter a number: "))

total = 0

for i in range(1, n + 1):
    total = total + i

print("Sum =", total)


student = {
    "name": "Shloka",
    "roll": 35,
    "marks": 85
}

for key, value in student.items():
    print(key, ":", value)


multiples = [3 * i for i in range(1, 11)]

print(multiples)


def is_even(n):
    return n % 2 == 0

number = int(input("Enter a number: "))

print(is_even(number))


def slope(p1, p2):
    x1, y1 = p1
    x2, y2 = p2

    if x2 - x1 == 0:
        return None

    return (y2 - y1) / (x2 - x1)


p1 = (2, 3)
p2 = (4, 7)

print("Slope =", slope(p1, p2))

x1 = float(input("Enter x1: "))
y1 = float(input("Enter y1: "))
x2 = float(input("Enter x2: "))
y2 = float(input("Enter y2: "))
dx = x2 - x1
dy = y2 - y1
print("dx =", dx)
print("dy =", dy)


age = int(input("Enter age: "))
if age >= 18:
    print("Eligible")
else:
    print("Not eligible")


x = float(input("Enter x: "))
y = float(input("Enter y: "))
if x == 0 and y == 0:
    print("Origin")
elif x == 0:
    print("Y-axis")
elif y == 0:
    print("X-axis")
elif x > 0 and y > 0:
    print("Quadrant I")
elif x < 0 and y > 0:
    print("Quadrant II")
elif x < 0 and y < 0:
    print("Quadrant III")
else:
    print("Quadrant IV")


num = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")


n = int(input("Enter n: "))
total = sum(range(1, n + 1))
print("Sum:", total)


student = {
    "name": "Aarav",
    "roll": 12,
    "marks": 89
}
for key, value in student.items():
    print(key, ":", value)


multiples_of_3 = [3 * i for i in range(1, 11)]
print(multiples_of_3)


def is_even(n):
    return n % 2 == 0


def slope(p1, p2):
    x1_p, y1_p = p1
    x2_p, y2_p = p2
    dx_p = x2_p - x1_p
    if dx_p == 0:
        return None
    return (y2_p - y1_p) / dx_p
```[cite: 1]

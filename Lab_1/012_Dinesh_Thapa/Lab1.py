print("Task 1")
x1 = float(input("Enter x1: "))
y1 = float(input("Enter y1: "))
x2 = float(input("Enter x2: "))
y2 = float(input("Enter y2: "))
dx = x2 - x1
dy = y2 - y1
print("dx =", dx)
print("dy =", dy)

print("Task 2")
age = int(input("Enter age: "))
if age >= 18:
    print("Eligible")
else:
    print("Not eligible")

print("Task 3")
x = float(input("Enter x: "))
y = float(input("Enter y: "))
if x > 0 and y > 0:
    print("Quadrant 1")
elif x < 0 and y > 0:
    print("Quadrant 2")
elif x < 0 and y < 0:
    print("Quadrant 3")
elif x > 0 and y < 0:
    print("Quadrant 4")
elif x == 0 and y == 0:
    print("Origin")
elif x == 0:
    print("Lies on Y-axis")
else:
    print("Lies on X-axis")

print("Task 4")
num = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

print("Task 5")
n = int(input("Enter n: "))
total = 0
for i in range(1, n + 1):
    total += i
print("Sum =", total)

print("Task 6")
student = {"name": "Alice", "roll": 1, "marks": 95}
for key, value in student.items():
    print(key, ":", value)

print("Task 7")
multiples_of_3 = [3 * i for i in range(1, 11)]
print(multiples_of_3)

print("Task 8")
def is_even(n):
    return n % 2 == 0

print(is_even(4))
print(is_even(7))

print("Task 9")
def slope(p1, p2):
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    if dx == 0:
        return None
    return dy / dx

print(slope((1, 2), (3, 6)))
print(slope((2, 3), (2, 8)))

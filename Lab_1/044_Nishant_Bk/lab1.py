# Q1
x1 = float(input("Enter x1: "))
y1 = float(input("Enter y1: "))
x2 = float(input("Enter x2: "))
y2 = float(input("Enter y2: "))
dx = x2 - x1
dy = y2 - y1
print(f"dx = {dx}, dy = {dy}")

# Q2
age = int(input("Enter age: "))
if age >= 18:
    print("Eligible")
else:
    print("Not Eligible")

# Q3
x = float(input("Enter x: "))
y = float(input("Enter y: "))
if x > 0 and y > 0:
    print("First Quadrant")
elif x < 0 and y > 0:
    print("Second Quadrant")
elif x < 0 and y < 0:
    print("Third Quadrant")
elif x > 0 and y < 0:
    print("Fourth Quadrant")
elif x == 0 and y == 0:
    print("Origin")
elif x == 0:
    print("Y-axis")
else:
    print("X-axis")

# Q4
num = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

# Q5
n = int(input("Enter n: "))
total = 0
for i in range(1, n + 1):
    total += i
print("Sum:", total)

# Q6
student = {"name": "Aarav", "roll": 12, "marks": 88}
for key, value in student.items():
    print(f"{key}: {value}")

# Q7
multiples_of_3 = [3 * i for i in range(1, 11)]
print(multiples_of_3)

# Q8
def is_even(n):
    return n % 2 == 0

print(is_even(4))
print(is_even(7))

# Q9
def slope(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    if x2 - x1 == 0:
        return None
    return (y2 - y1) / (x2 - x1)

print(slope((2, 3), (6, 11)))
print(slope((4, 1), (4, 9)))

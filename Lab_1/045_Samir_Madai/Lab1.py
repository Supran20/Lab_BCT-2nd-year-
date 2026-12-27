# 1. Find dx and dy
x1 = float(input("Enter x1: "))
y1 = float(input("Enter y1: "))
x2 = float(input("Enter x2: "))
y2 = float(input("Enter y2: "))

print("dx =", x2 - x1)
print("dy =", y2 - y1)


# 2. Check eligibility (age 18 or older)
age = int(input("Enter your age: "))

if age >= 18:
    print("Eligible")
else:
    print("Not eligible")


# 3. Find the quadrant or axis for a point
x = float(input("Enter x: "))
y = float(input("Enter y: "))

if x == 0 and y == 0:
    print("Origin")
elif x == 0:
    print("On the y-axis")
elif y == 0:
    print("On the x-axis")
elif x > 0 and y > 0:
    print("Quadrant I")
elif x < 0 and y > 0:
    print("Quadrant II")
elif x < 0 and y < 0:
    print("Quadrant III")
else:
    print("Quadrant IV")


# 4. Print the multiplication table
number = int(input("Enter a number: "))

for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")


# 5. Sum numbers from 1 to n
n = int(input("Enter n: "))

if n < 1:
    print("Please enter a positive integer.")
else:
    print("Sum =", sum(range(1, n + 1)))


# 6. Create and print a student dictionary
student = {
    "name": input("Enter student name: "),
    "roll": input("Enter roll number: "),
    "marks": float(input("Enter marks: "))
}

for key, value in student.items():
    print(key, ":", value)


# 7. First 10 multiples of 3
multiples = [3 * i for i in range(1, 11)]
print(multiples)


# 8. Function that checks whether a number is even
def is_even(n):
    return n % 2 == 0


# Example:
print(is_even(8))  # True


# 9. Calculate the slope between two points
def slope(p1, p2):
    x1, y1 = p1
    x2, y2 = p2

    if x2 == x1:
        return None

    return (y2 - y1) / (x2 - x1)


# Example:
print(slope((1, 2), (3, 6)))  # 2.0

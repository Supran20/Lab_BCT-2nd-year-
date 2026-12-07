#Task 1: Ask the user for x1, y1, x2, y2, then print dx = x2 - x1 and dy = y2 - y1.
x1 = float(input("Enter co-ordinates of x1: "))
y1 = float(input("Enter co-ordinates of y1: "))
x2 = float(input("Enter co-ordinates of x2: "))
y2 = float(input("Enter co-ordinates of y2: "))

dx = x2 - x1
dy = y2 - y1

print("dx =", dx)
print("dy =", dy)

#Task 2:  Take the age of a person and test whether they are eligible or not (eligible age 18).
age = int(input("Enter your age: "))

if age >= 18:
    print("Eligible")
else:
    print("Not Eligible")

#Task 3:  Given a point (x, y), print which quadrant it is in (or whether it lies on an axis).
x = int(input("Enter x: "))
y = int(input("Enter y: "))

if x == 0 and y == 0:
    print("Origin")
elif x > 0 and y > 0:
    print("First Quadrant")
elif x < 0 and y > 0:
    print("Second Quadrant")
elif x < 0 and y < 0:
    print("Third Quadrant")
elif x > 0 and y < 0:
    print("Fourth Quadrant")
elif x == 0:
    print("Y-axis")
else:
    print("X-axis")

#Task 4:  Print the multiplication table of a number entered by the user.
a = int(input("Enter a number: "))

for i in range(1, 11):
    print(a, "x", i, "=", a * i)

#Task 5:  Print the sum of all numbers from 1 to n (user input).
n = int(input("Enter a number: "))
sum = 0
for i in range(1, n + 1):
    sum = sum + i
print("Sum:",sum)

#Task 6:  Create a dictionary for a student with keys name, roll, and marks. Print each key and value using .items().
student = {
    "name": "Nirajan",
    "roll": 24,
    "marks": 85
}

for key, value in student.items():
    print(key,value)

#Task 7:  Use a list comprehension to generate the first 10 multiples of 3.
multiples = [3 * i for i in range(1, 11)]

print(multiples)

#Task 8:  Write is_even(n) that returns True or False.
def is_even(n):
    if a%2==0:
        return "Even"
    else:
        return "Odd"
is_even(2)

#Task 9:  Write slope(p1, p2) that returns dy/dx, or None for a vertical line.
def slope(p1, p2):
    if p2[0] - p1[0] == 0:
        return "None for a vertical line"

    return (p2[1] - p1[1]) / (p2[0] - p1[0])


print(slope((2, 3), (4, 7)))
print(slope((2, 3), (2, 7)))

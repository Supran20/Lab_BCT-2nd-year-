Q.1.Ask the user for x1,y1,x2,y2. then print dx=x2-x1 and dy=y2-y1

x1 = float(input("Enter x1: "))
y1 = float(input("Enter y1: "))
x2 = float(input("Enter x2: "))
y2 = float(input("Enter y2: "))

dx = x2 - x1
dy = y2 - y1

print("dx =", dx)
print("dy =", dy)

Q.2.Take a number from the user and print whether it is positive, negative, or zero

num = int(input("Enter a number: "))
if num > 0:
    print("The number is positive")
elif num < 0:
    print("The number is negative")
else:
    print("The number is zero")

Q.3.Given a point (x,y) which quadrant it is in (or whether it lies on an axes) 

x = int(input("Enter x: "))
y = int(input("Enter y: "))
if x > 0 and y > 0:
    print("The point lies in the First Quadrant")
elif x < 0 and y > 0:
    print("The point lies in the Second Quadrant")
elif x < 0 and y < 0:
    print("The point lies in the Third Quadrant")
elif x > 0 and y < 0:
    print("The point lies in the Fourth Quadrant")
elif x == 0 and y == 0:
    print("The point lies at the Origin")
elif x == 0:
    print("The point lies on the Y-axis")
else:
    print("The point lies on the X-axis")

Q.4.Print the multiplication table of a number entered by the user

num = int(input("Enter a number: "))
for i in range(1, 11):
    print(num, "x", i, "=", num * i)

Q.5.Print the sum of all numbers from 1 to n(user input)

n = int(input("Enter a number: "))
total = 0
for i in range(1, n + 1):
    total = total + i
print("Sum =", total)


Q.6.Create a dictionary for a student with keys name,roll, and marks. Print each key and value using .items()

student = {
    "name": "Ram",
    "roll": 101,
    "marks": 85
}
for key, value in student.items():
    print(key, ":", value)

Q.7 Use a list comprehension to generate the first 10 multiples of 3

multiples = [3 * i for i in range(1, 11)]
print(multiples)


Q.8.Write is_even(n) that returns True or False.

def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False
n = int(input(“Enter a number: “))
print(is_even(n))

Q.9.Write slope(p1,p2) that returns dy/dx, or None for a vertical line

def slope(p1, p2):
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    if dx == 0:
        return None
    else:
        return dy / dx
p1 = (2, 3)
p2 = (4, 7)
print(slope(p1, p2))

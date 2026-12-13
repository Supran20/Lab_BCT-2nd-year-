
# Task 1: Ask the user for x1, y1, x2, y2, then print dx and dy.

x1 = int(input("Enter x1: "))
x2 = int(input("Enter x2: "))
y1 = int(input("Enter y1: "))
y2 = int(input("Enter y2: "))

print("dx =", x2-x1)
print("dy =", y2-y1)


# Task 2: Check whether a person is eligible to vote (eligible age 18).

age = int(input("Enter age of person: "))

if(age >= 18):
    print("Eligible to vote")
else:
    print("Not eligible to vote")


# Task 3: Print the multiplication table of a number entered by the user.

n = int(input("Enter any number: "))

for i in range(1, 11):
    print(n, "*", i, "=", n*i)


# Task 4: Print the sum of all numbers from 1 to n.

n = int(input("Enter any number: "))
s = 0

for i in range(1, n+1):
    s = s+i

print("Sum is =", s)


# Task 5: Given a point (x, y), print which quadrant it is in or whether it lies on an axis.

x = int(input("Enter x-coordinate: "))
y = int(input("Enter y-coordinate: "))

if(x > 0 and y > 0):
    print("First quadrant")
elif(x < 0 and y > 0):
    print("Second quadrant")
elif(x < 0 and y < 0):
    print("Third quadrant")
elif(x > 0 and y < 0):
    print("Fourth quadrant")
elif(x == 0 and y == 0):
    print("Lies on origin")
elif(x == 0):
    print("Lies on y-axis")
elif(y == 0):
    print("Lies on x-axis")


# Task 6: Write is_even(n) that returns True or False.

def is_even(n):
    if(n % 2 == 0):
        return True
    else:
        return False

num = int(input("Enter any number: "))
print(is_even(num))


# Task 7: Write slope(p1, p2) that returns dy/dx, or None for a vertical line.

def slope(p1, p2):
    dx = p2[0]-p1[0]
    dy = p2[1]-p1[1]

    if(dx == 0):
        return None
    else:
        m = dy/dx
        return m

p1 = (2, 3)
p2 = (4, 9)

print(slope(p1, p2))


# Task 8: Use a list comprehension to generate the first 10 multiples of 3.

mul_of_3 = [3*i for i in range(1, 11)]
print(mul_of_3)


# Task 9: Create a dictionary for a student with keys name, roll, and marks.
# Print each key and value using items().

student = {"name": "Ram", "roll": 5, "marks": 90}

for key, value in student.items():
    print(key, ":", value)

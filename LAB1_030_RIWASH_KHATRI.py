#Task 1:  Ask the user for x1, y1, x2, y2, then print dx = x2 - x1 and dy = y2 - y1.
x1 = int(input("Enter x1:"))
y1 = int(input("Enter y1:"))
x2 = int(input("Enter x2:"))
y2 = int(input("Enter y2:"))

dx = x2 - x1
dy = y2 - y1

print("dx = ", dx)
print("dy =", dy)

#Task 2:  Take the age of a person and test whether they are eligible or not (eligible age 18).

age = int(input("Enter your age:"))

if age >= 18:
    print("Eligible")
else:
    print("Not Eligible")

#Task 3:  Given a point (x, y), print which quadrant it is in (or whether it lies on an axis).

x = int(input("Enter x :"))
y = int(input("Enter y :"))

if x>0 and y>0:
    print("First Quadrant")
elif x< 0 and y > 0:
    print("Second Quadrant")
elif x < 0 and y < 0:
    print("Third Quadrant")
elif x > 0 and y < 0:
    print("Fourth Quadrant")
elif x == 0 and y == 0:
    print("Origin")
elif x == 0:
    print(" y axis")
else :
    print("x axis")

#Task 4:  Print the multiplication table of a number entered by the user.
n = int(input("enter a number:"))

for i in range(1, 11):
    print(n, "x",i ,"=", n*i)

#Task 5:  Print the sum of all numbers from 1 to n (user input).

n = int(input("Enter a number:"))
total = 0

for i in range(1,n+1):
    total = total +i
    
print("Sum=",total)

#Task 6:  Create a dictionary for a student with keys name, roll, and marks. Print each key and value using .items().

student = {"name":"Riwash", "roll":30, "marks":86}

for key, value in student.items():
    print(key, ":", value)

#Task 7:  Use a list comprehension to generate the first 10 multiples of 3.

multiplies = [3 *i for i in range(1,11)]

print(multiplies)

#Task 8:  Write is_even(n) that returns True or False.
def is_even(n):
    if n%2 == 0:
        return True 
    else:
        return False
    
num = int(input("Enter a number:"))
    
print(is_even(num))

#Task 9:  Write slope(p1, p2) that returns dy/dx, or None for a vertical line.
def slope(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    
    dx = x2 -x1
    dy = y2-y1
    
    if dx == 0:
        return None
    else:
        return dy/dx
    
p1 = (2,3)
p2 = (4,7)

print("slope =", slope(p1,p2))
    

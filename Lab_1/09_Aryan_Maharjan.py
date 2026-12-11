#Difference between two coordinate points:
x1 = float(input("Enter first x coordinate: "))
y1 = float(input("Enter first y coordinate: "))
x2 = float(input("Enter second x coordinate: "))
y2 = float(input("Enter second y coordinate: "))
dx = x2 - x1
dy = y2 - y1
print("Difference in x:", dx)
print("Difference in y:", dy)

#Check age eligibility:
age = int(input("Please enter your age: "))
if age >= 18:
 print("You are eligible.")
else:
 print("You are not eligible.")

#Identify the quadrant of a point:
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

#Print a multiplication table:
a = int(input("Enter the number for multiplication: "))
for i in range(1, 11):
print(a, "*", i, "=", a * i)

#Calculate the sum from 1 to n:
n = int(input("Enter the limit: "))
total = 0
for i in range(1, n + 1):
 total = total + i
print("The total sum is:", total)

# Create and display a student dictionary:
student = {
 "name": "Aryan",
 "roll": 9,
 "marks": 81
}
for key, value in student.items():
  print("Student", key, ":", value)

#Generate multiples of 3:
multiples = [3 * i for i in range(1, 11)]
print("First ten multiples of 3 are:", multiples)

#Check whether a number is even or odd:
def is_even(n):
 if n % 2 == 0:
 return True
 else:
 return False
num = int(input("Enter a number to check: "))
print("Is the number even?", is_even(num))

#Calculate the slope between two points:
def slope(p1, p2):
 if p2[0] - p1[0] == 0:
 return None
return (p2[1] - p1[1]) / (p2[0] - p1[0])
print("Slope of first line:", slope((2, 3), (4, 7)))
print("Slope of vertical line:", slope((2, 3), (2, 7)))






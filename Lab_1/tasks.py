Task 1:  Ask the user for x1, y1, x2, y2, then print dx = x2 - x1 and dy = y2 - y1.
x1=float(input("enter x1:"))
x2=float(input("enter x2:"))
y1=float(input("enter y1:"))
y2=float(input("enter y2:"))
dx=x2-x1
dy=y2-y1
print("dx=",dx)
print("dy=",dy)
Output: 
Enter x1: 2 
Enter y1: 3 
Enter x2: 7 
Enter y2: 11 
dx = 5.0 
dy = 8.0 


Task 2:  Take the age of a person and test whether they are eligible or not (eligible age 18).
age = int(input("Enter age: ")) 
if age >= 18:   
  print("Eligible") 
else:    
  print("Not eligible") 
Output: 
Enter age: 20 
Eligible 
Enter age: 15 
Not eligible


Task 3:  Given a point (x, y), print which quadrant it is in (or whether it lies on an axis).
x = float(input("Enter x: ")) 
y = float(input("Enter y: ")) 
if x == 0 and y == 0:
    print("Origin") 
elif x == 0:    
  print("On the y-axis") 
elif y == 0:    
  print("On the x-axis")
elif x > 0 and y > 0:    
  print("First quadrant") 
elif x < 0 and y > 0:    
  print("Second quadrant") 
elif x < 0 and y < 0:    
  print("Third quadrant")
else:    
  print("Fourth quadrant") 
Output: 
Enter x: 3 
Enter y: 4 
First quadrant


Task 4:  Print the multiplication table of a number entered by the user.
n = int(input("Enter a number: ")) 
for i in range(1, 11):    
  print(n, "x", i, "=", n * i)
Output: 
Enter a number: 5 
5 x 1 = 5 
5 x 2 = 10 
5 x 3 = 15 
5 x 4 = 20 
5 x 5 = 25 
5 x 6 = 30 
5 x 7 = 35 
5 x 8 = 40 
5 x 9 = 45 
5 x 10 = 50


Task 5:  Print the sum of all numbers from 1 to n (user input).
n = int(input("Enter n: ")) 
total = 0 
for i in range(1, n + 1):    
  total = total + i 
print("Sum =", total)
Output: 
Enter n: 10 
Sum = 55


Task 6:  Create a dictionary for a student with keys name, roll, and marks. Print each key and value using .items().
student = {"name": "Ram", "roll": 12, "marks": 85} 
for key, value in student.items():    
  print(key, ":", value) 
Output:
name : Ram 
roll : 12 
marks : 85


Task 7:  Use a list comprehension to generate the first 10 multiples of 3.
multiples = [3 * i for i in range(1, 11)] 
print(multiples) 
Output: 
[3, 6, 9, 12, 15, 18, 21, 24, 27, 30]


Task 8:  Write is_even(n) that returns True or False.
def is_even(n):    
  if n % 2 == 0:        
    return True    
  else:        
    return False 
    
print(is_even(8)) 
print(is_even(7)) 
Output: 
True 
False


Task 9:  Write slope(p1, p2) that returns dy/dx, or None for a vertical line.
def slope(p1, p2):    
  dx = p2[0] - p1[0]    
  dy = p2[1] - p1[1]    
  if dx == 0:        
    return None    
  return dy / dx 

  print(slope((1, 2), (3, 6))) 
  print(slope((2, 1), (2, 5))) 
Output: 
2.0 
None

#1. Take x1, yl, x2, y2, then print dx = x2 - x1 and dy = y2 - yl.

# taking inputs
x1= int(input("Enter x1: "))
x2= int(input("Enter x2: "))
y1= int(input("Enter y1: "))
y2= int(input("Enter y2: "))

# calculating values
dx= x2-x1
dy= y2-y1

# displaying results
print("dx: ",dx)
print("dy: ",dy)

# Take the age, test whether they are eligible or not (eligible age 18).

#2.taking input age of person
age = int(input("Enter the age: "))
# comparing with eligible age 
if age >= 18:
    print("\n This person is eligible. AGE: ",age)
else:
    print("\nThis person is not eligible. AGE: ",age)

# 3. A point (x, y), print which quadrant it is in (or whether it lies on an axis).

x= int(input("Enter value of x: "))
y= int(input("Enter value of y: "))

if x>0 and y>0:
    print("point lies in 1st: ",(x,y))
elif x<0 and y>0:
    print("point lies in 2nd: ",(x,y))
elif x<0 and y<0:
    print("point lies in 3rd: ",(x,y))
elif x>0 and y<0:
    print("point lies in 4th: ",(x,y))
elif x==0:
    print("point lies on y-axis: ",(x,y))
elif y==0:
    print("point lies on x-axis: ",(x,y))   
elif x==0 and y==0:
    print("point lies on origin: ",(x,y))

#4. Print multiplication table of number entered by the user.
num = int(input("Enter a number: "))
for i in range(1,11): #(start, stop)
    print(num, "*", i, "=", num*i)

# 5.Print the sum of all numbers from 1 to n (user input).
n= int(input("Enter the value of n: "))
sum=0
for i in range(1,n+1,1):
    sum +=i    
print(f"sum of {n} numbers: ",sum)

#6.Create a dictionary for a student with keys name, roll, and marks. Print each key and value using .items).

student = {"name": "Suraj", "roll": 38, "marks": 50} #key : values

for key, val in student.items():
    print(key, ":", val)

#7.Use a list comprehension to generate the first 10 multiples of 3.

mult = [3*i for i in range(1,11)] #list
print(mult) #prints the list of multiples of 3

#8.Write is_even(n) that returns True or False.

def is_even(n):
    if n%2==0:
        return True
    else:
        return False
    
n= int(input("Enter a number: "))
print(f"{n} is even:", is_even(n))


#9.Write slope(p1, p2) that returns dy/dx, or None for a vertical line.

def slope(p1, p2):
    if p1[0] == p2[0]:
        return None
    return (p2[1] - p1[1]) / (p2[0] - p1[0])

x1= int(input("Enter x1: "))
y1= int(input("Enter y1: "))
x2= int(input("Enter x2: "))
y2= int(input("Enter y2: "))
p1 = (x1, y1)
p2 = (x2, y2)
print(f"dy/dx: ", slope(p1, p2))
    

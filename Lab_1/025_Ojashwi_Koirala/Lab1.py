#to print dx and dy

x1 = int(input("enter x1: "))
x2 = int(input("enter x2: "))
y1 = int(input("enter y1: "))
y2 = int(input("enter y2: "))

dx = x2 - x1
dy = y2 - y1

print("dx:", dx)
print("dy:", dy)


#to print whether the given number is positive, negative or zero

num = int(input("enter a number: "))

if num > 0:
    print("positive")

elif num < 0:
    print("negative")

else:
    print("zero")


#to print which quadrant given point lies in

x = int(input("enter x coordinate: "))
y = int(input("enter y coordinate: "))

if x > 0 and y > 0:
    print("point lies in first quadrant")

elif x < 0 and y > 0:
    print("point lies in second quadrant")

elif x < 0 and y < 0:
    print("point lies in third quadrant")

elif x > 0 and y < 0:
    print("point lies in fourth quadrant")

else:
    print("point lies on the axis")


#to print the multiplication table of a given number

num = int(input("enter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)



#to print the sum of all numbers from 1 to n

n = int(input("enter a number: "))

sum = 0
for i in range(1, n + 1):
    sum += i

print("sum:", sum)



#dictionary for a student with keys name, roll and marks

student = {
    "name": "Ojashwi Koirala",
    "roll": 25,
    "marks": 90
}

for key, value in student.items():
    print(f"{key}: {value}")



#to generate the first 10 multiples of 3 using list comprehension

multiples_of_3 = [3 * i for i in range(1, 11)]
print("First 10 multiples of 3:", multiples_of_3)



#is_even(n) that returns true or false

n = int(input("enter a number: "))

def is_even(n):
    return n % 2 == 0

if(is_even(n)):
    print(n, "is even")
else:
    print(n, "is not even") 



#to find slope (p1,p2) that returns dy/dx or none for a vertical line

def slope(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    if x2 - x1 == 0:
        return None          # vertical line
    return (y2 - y1) / (x2 - x1)

print(slope((1, 2), (4, 8)))   
print(slope((3, 1), (3, 9)))  

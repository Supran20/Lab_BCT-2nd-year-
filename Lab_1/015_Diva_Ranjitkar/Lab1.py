#1
x1=int(input("Enter x1"))
x2=int(input("Enter x2"))
y1=int(input("Enter y1"))
y2=int(input("Enter y2"))
dx=x2-x1
dy=y2-y1
print(f"dx={dx},dy={dy}")

#2
age=int(input("Enter age"))
if age>18:
    print("Eligible")
else:
    print("Not Eligible")

#3
x=float(input("Enter x coordinate"))
y=float(input("Enter y coordinate"))
if x>0 and y>0:
    print("First Quadrant")
elif x<0 and y>0:
    print("Second Quadrant")
elif x<0 and y<0:
    print("Third Quadrant")
elif x>0 and y<0:
    print("Fourth Quadrant")
elif x==0 and y==0:
    print("Origin")
elif x==0:
    print("lies on the y-axis")
else: 
    print("lies on the x-axis")

#4
num=int(input("Enter a number"))
for i in range(1,11):
        print(f"(num) x {i}={num*i}")


#5
n=int(input("Enter a number:"))
total=sum(range(1, n+1))
print(f"sum from 1 to {n} is {total}")

#6 Dictionaries
student={"name":"Ram","roll":"1","marks":"90"}
print(student)
print(student["name"])
print(student["roll"])
print(student["marks"])
for key, value in student.items():
    print(key, ":", value)

#7
mul=[3*i for i in range (1,11)]
print(mul)


#8
def is_even(n):
    if n%2==0:
        return True
    else: 
        return False
num=int(input("Enter a number:"))
print(is_even(num))


#9
def slope(p1,p2):
    dx=p2[0] - p1[0]
    dy=p2[1] - p1[1]
    if dx==0:
        return None
    else:
        return dy/dx
p1=(2,3)
p2=(4,7)
print("slope =",slope (p1,p2))
        
    

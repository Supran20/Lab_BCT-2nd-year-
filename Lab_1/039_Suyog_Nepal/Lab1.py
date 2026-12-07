# Task 1
x1=int(input("Enter x1: "))
y1=int(input("Enter y1: "))
x2=int(input("Enter x2: "))
y2=int(input("Enter y2: "))
dx=x2-x1
dy=y2-y1
print("dx =",dx)
print("dy =",dy)

# Task 2
age=int(input("Enter age: "))
if age>=18:
    print("Eligible")
else:
    print("Not Eligible")

# Task 3
x=int(input("Enter x: "))
y=int(input("Enter y: "))
if x>0 and y>0: print("Quadrant I")
elif x<0 and y>0: print("Quadrant II")
elif x<0 and y<0: print("Quadrant III")
elif x>0 and y<0: print("Quadrant IV")
elif x==0: print("Y-axis")
elif y==0: print("X-axis")

# Task 4
n=int(input("Enter a number: "))
for i in range(1,11):
    print(f"{n} x {i} = {n*i}")

# Task 5
n=int(input("Enter n: "))
print("Sum =", sum(range(1,n+1)))

# Task 6
student={"name":"Ram","roll":1,"marks":88}
for k,v in student.items():
    print(k,":",v)

# Task 7
multiples=[3*i for i in range(1,11)]
print(multiples)

# Task 8
def is_even(n):
    return n%2==0
print(is_even(8))
print(is_even(7))

# Task 9
def slope(p1,p2):
    x1,y1=p1
    x2,y2=p2
    if x2==x1:
        return None
    return (y2-y1)/(x2-x1)

print(slope((2,3),(6,11)))

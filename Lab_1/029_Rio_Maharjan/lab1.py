Task 1
x1=float(input("enter x1:"))
y1=float(input("enter y1:"))
x2=float(input("enter x2:"))
y2=float(input("enter y2:"))
dx=x2-x1
dy=y2-y1
print("dx-",dx)
print("dy-",dy)

Task 2
age - int(input("enter age:"))
if age>-18:
    print("eligible)
          else:print("ot eligible")

Task 3
x-float(input("enter x:"))
y-float(input("enter y:"))
if x--0 and y--0:
    print("origin")
elif x--0:
  print("on the y-axis")
elif y--0:
  print("on the x-axis")
elif x>0 and y>0:
  print("first quadrant")
elif x<0 and y<0:
  print("second quadrant")
elif x<0 and y<0:
  print("third quadrant")
else:
  print("fourth quadrant:")


Task 4
n=int(input("enter a number:"))
for i in range(1,11):
  print(n,"x",i,"=",n*i)


Task 5
n=int(input("enter n:"))
total=0
for i in range(1,n+1):
  total = total+i
print("sum=",total)

Task 6
student-{"name": "Ram", "roll":12,"marks":85}
for ket,value in student.items():
  print(ket,":",value)

Task 7
multiples -[3*i for i in range(1,11)]
print(multiples)

Task 8
def is_even(n):
  if n%2==0:
    return True
  else:
    return False
print(is_even(8))
print(is_even(7))


Task 9
def slope(p1,p2):
  dx-p2[0]-p1[0]
  dy-p2[1]-p1[1]
  if dx--0:
    return None
  return dy/dx
print(slope((1,2),(3,6)))
print(slope((2,1),(2,5)))

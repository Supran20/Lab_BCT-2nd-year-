x1=int(input("Enter the value of x1:"))
y1=int(input("Enter the value of y1:"))

x2=int(input("Enter the value of x2:"))
y2=int(input("Enter the value of y2:"))

p1=(x1,y1)
p2=(x2,y2)


def slope(p1,p2):

   x1,y1=p1
   x2,y2=p2

   dx=x2-x1
   dy=y2-y1
    
   if dx == 0:
    return None

   else:
    return dy/dx

print(slope(p1,p2))


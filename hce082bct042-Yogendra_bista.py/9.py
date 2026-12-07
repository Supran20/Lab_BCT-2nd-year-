def slope(p1,p2):
    x1,y1=p1
    x2,y2=p2
    
    dx= x2-x1
    dy=y2-y1

    if dx==0:
        return None
    else:
        return dy/dx
   
x1 = float(input("enter x1:"))
y1 = float(input("enter y1:"))
p1=(x1,y1)

x2=float(input("enter x2:"))
y2=float(input("enter y2:"))
p2=(x2,y2)

print(slope(p1, p2))


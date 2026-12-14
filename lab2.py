import math
import matplotlib.pyplot as plt

def dda_line(x1,y1,x2,y2):
    dx=x2-x1
    dy=y2-y1
    
    steps = max(abs(dx),abs(dy))
    if steps ==0:
        return[(x1,y1)]
    
    x_inc = dx/steps
    y_inc = dy/steps
    
    x=x1
    y=y1
    
    points=[]
    
    for i in range(steps +1):
        points.append((round(x),round(y)))
        x= x+ x_inc
        y= y+y_inc

    return points



    

def plot_line(points,x1,xx2,y1,y2):
    x_points = [p[0] for p in points]
    y_points = [p[1] for p in points]
    
    plt.plot(x_points,y_points,'ro-')
    plt.title("DDA line Drawing Algorithm")
    plt.xlabel("x-axis")
    plt.ylabel("y_axis")
    plt.grid(True)
    plt.axis('equal')
    plt.show()
    
x1= int(input("enter x1:"))
y1=int(input("enter y1:"))
x2=int(input("enter x2:"))
y2=int(input("enter y2:"))

pts=dda_line(x1,y1,x2,y2)
print("points:",pts)
plot_line(pts,x1,y1,x2,y2)

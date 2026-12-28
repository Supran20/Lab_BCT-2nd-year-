import matplotlib.pyplot as plt 


def bresenhams(x1,y1,x2,y2):
    pts= []
    dx=abs(x2-x1)
    dy=abs(y2-y1)

    if x2 > x1: 
        Ix = 1 
    else: 
        Ix =-1 
    
    if y2>y1:
        Iy=1 
    else: 
        Iy= -1

    x = x1
    y = y1 
    pts = [(x,y)]
    




    if(dx>dy):
        p = 2 * dy - dx

        for i in range(dx):
            if p < 0 :
                x= x+1 
                y=y 
                p=p+2*dy
            else:
                x=x+1 
                y=y+1
                p=p+2*dy-2*dx 
            pts.append((x,y))


        
    else:
        p=2*dx - dy 

        for i in range(dy):
            if p < 0:
                x= x
                y= y+1
                p = p + 2* dx 
            else: 
                x=x+1 
                y= y+1 
                p = p + 2 * dx - dy 
            pts.append((x,y))
    return pts


x1=int(input("enter x1:"))
y1=int(input("enter y1:"))
x2=int(input("enter x2:"))

y2=int(input("enter y2:"))

points = bresenhams(x1,y1,x2,y2)

x_vals = [pt[0] for pt in points]
y_vals = [pt[1] for pt in points]


plt.plot(x_vals,y_vals)



plt.grid(True)
plt.xlabel("X")
plt.ylabel("Y")
plt.show()         

                

                
      




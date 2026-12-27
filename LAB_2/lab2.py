import matplotlib.pyplot as plt

def dda_line(x1,y1,x2,y2):

   
    #calculate dx and dy
    dx = x2 - x1
    dy = y2 - y1
    
    #calculate the value of step
    if abs(dx) > abs(dy):
        step = abs(dx)
    else:
        step = abs(dy)
# select the raster unit and initialize x,y
    x_inc = dx/step
    y_inc = dy/step
    x=float(x1)
    y=float(y1)

#lists to store pixel coordinates
    x_points=[round(x)]
    y_points=[round(y)]
    

    #increment and plot pixels for 'step' iterations
    for _ in range(int(step)):
        x= x + x_inc
        y= y + y_inc
        x_points.append(round(x))
        y_points.append(round(y))

    print("Plotted points(x,y):",list(zip(x_points,y_points)))
    #plotting the graph
    plt.figure(figsize=(6,6))
    plt.plot(x_points, y_points,marker='s',markersize=10,linestyle='-',color='blue',label='DDA Pixels')
    plt.xlim(0,12)
    plt.ylim(0,10)
    plt.title(f"DDA Line from ({x1},{y1})to ({x2},{y2}")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.grid(True)
    plt.xticks(range(min(x_points)-1,max(x_points)+2))
    plt.yticks(range(min(y_points)-1,max(y_points)+2))
    plt.legend()
    plt.show()
    
x1, y1= 2,3
x2, y2= 10,8
dda_line(x1,y1,x2,y2)

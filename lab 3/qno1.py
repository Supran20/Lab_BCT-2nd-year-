import matplotlib.pyplot as plt

def bresenham_line(x1, y1, x2, y2):
    dx= abs(x2-x1)
    dy= abs(y2-y1)

    step_x= 1 if x2 > x1 else -1
    step_y= 1 if x2 > x1 else -1

    value= dx-dy
    x,y = x1, y1
    points = []

    while True:
        points.append((x,y))

        if x == x2 and y == y2:
            break

        v2= 2* value

        if v2 > -dy:
            value -= dy
            x += step_x

        if v2 < dx:
            value += dx
            y += step_y

    return points

x1= int(input("Enter x1: "))
y1= int(input("Enter y1: "))
x2= int(input("Enter x2: "))
y2= int(input("Enter y2: "))

points = bresenham_line(x1, y1, x2, y2)
print("Plotted Points:", points)

x_vals , y_vals = zip(*points)

plt.plot(x_vals, y_vals, marker='o', color='blue')
#plt.title("Bresenham's Line drawing algorithm")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.axis('equal')
plt.show()


import matplotlib.pyplot as plt

def octant_points(xc, yc, x, y):

    return[
        (x+xc , y+yc),
        (-x +xc, y+yc),
        (x+xc , -y+yc),
        (-x+xc , -y+yc),
        (y+xc , x+yc),
        (-y+xc , x+yc),
        (y+xc , -x+yc),
        (-y+xc , -x+yc),
    ]

def decision_parameter(p, x, y):

    if p <0:
        x = x +1 
        p += 2*x+1

    else:

        x = x + 1
        y = y -1 
        p += 2* x -2 * y + 1
        return x,y,p

def circle(xc, yc, r):

    x, y = 0, r
    p = 5/4-r

    points = octant_points(xc, yc, x, y)

    while x<y:
        x,y,p = decision_parameter(p, x, y)
        points.extend(octant_points(xc, yc, x, y))

    return points

def plot_circle(points, xc, yc, r):

    x= [pt[0] for pt in points]
    y = [pt[1] for pt in points]

    plt.figure(figsize=(6, 6))
    plt.scatter(x, y, marker="o", color="blue")
    plt.title(f"Midpoint Circle (center=({xc}, {yc}), r={r})")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.grid(True)
    plt.axis("equal")
    plt.show()

def read_circle_input():

    xc = int(input("enter xc:"))
    yc = int(input("enter yc:"))
    r = int(input("enter r:"))
    return xc, yc, r

def logic():

    xc, yc, r = read_circle_input()
    points = circle(xc, yc, r)
    print("Plotted points:",points)
    plot_circle(points, xc, yc, r)

if __name__ == "__main__": #main prevents logic from auto run or prompt for input
    logic()



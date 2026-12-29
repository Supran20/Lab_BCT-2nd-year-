import matplotlib.pyplot as plt

def bresenham(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    sx = 1 if x2 >= x1 else -1
    sy = 1 if y2 >= y1 else -1
    x, y = x1, y1
    steps = []

    if dx >= dy:
        p = 2 * dy - dx
        for k in range(dx + 1):
            steps.append((k, "-" if k == 0 else p, x, y))
            if p < 0:
                p += 2 * dy
            else:
                y += sy
                p += 2 * (dy - dx)
            x += sx
    else:
        p = 2 * dx - dy
        for k in range(dy + 1):
            steps.append((k, "-" if k == 0 else p, x, y))
            if p < 0:
                p += 2 * dx
            else:
                x += sx
                p += 2 * (dx - dy)
            y += sy

    return steps

def print_table(steps):
    print("Step\tp\t(x, y)")
    for k, p, x, y in steps:
        print(f"{k}\t{p}\t({x}, {y})")

def plot_graph(steps):
    xs = [row[2] for row in steps]
    ys = [row[3] for row in steps]

    plt.plot(xs, ys, marker="o")
    plt.title("Bresenham's Line Algorithm")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.grid(True)
    plt.show()

x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))
x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))

data = bresenham(x1, y1, x2, y2)
print_table(data)
plot_graph(data)

# Question 1: Write a Python program to draw a line between two user-input points (x1, y1) and (x2, y2) using Bresenham's Line Drawing Algorithm, print the plotted points, and plot the line visually using matplotlib.

import matplotlib.pyplot as plt

def bresenham_line(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    lx = 1 if x2 > x1 else -1
    ly = 1 if y2 > y1 else -1

    x, y = x1, y1
    points = [(x, y)]

    if dx >= dy:
        p = 2 * dy - dx
        for _ in range(dx):
            if p < 0:
                x = x + lx
                p = p + 2 * dy
            else:
                x = x + lx
                y = y + ly
                p = p + 2 * dy - 2 * dx
            points.append((x, y))
    else:
        p = 2 * dx - dy
        for _ in range(dy):
            if p < 0:
                y = y + ly
                p = p + 2 * dx
            else:
                x = x + lx
                y = y + ly
                p = p + 2 * dx - 2 * dy
            points.append((x, y))

    return points

x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))
x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))

points = bresenham_line(x1, y1, x2, y2)
print("Plotted Points:", points)

x_vals = [pt[0] for pt in points]
y_vals = [pt[1] for pt in points]

plt.plot(x_vals, y_vals, marker='o', color='blue')
plt.title("Bresenham's Line Drawing Algorithm")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.show()

# Question 2: Write a Python program to draw an 8×8 chessboard grid using Bresenham's Line Drawing Algorithm and matplotlib.

import matplotlib.pyplot as plt

def bresenham_line(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    lx = 1 if x2 > x1 else -1
    ly = 1 if y2 > y1 else -1

    x, y = x1, y1
    points = [(x, y)]

    if dx >= dy:
        p = 2 * dy - dx
        for _ in range(dx):
            if p < 0:
                x += lx
                p += 2 * dy
            else:
                x += lx
                y += ly
                p += 2 * dy - 2 * dx
            points.append((x, y))
    else:
        p = 2 * dx - dy
        for _ in range(dy):
            if p < 0:
                y += ly
                p += 2 * dx
            else:
                x += lx
                y += ly
                p += 2 * dx - 2 * dy
            points.append((x, y))

    return points

plt.figure(figsize=(6, 6))
size = 8
for y in range(size + 1):
    pts = bresenham_line(0, y, size, y)
    plt.plot(
        [pt[0] for pt in pts],
        [pt[1] for pt in pts],
        color='black',
        linewidth=1.5
    )
  
for x in range(size + 1):
    pts = bresenham_line(x, 0, x, size)
    plt.plot(
        [pt[0] for pt in pts],
        [pt[1] for pt in pts],
        color='black',
        linewidth=1.5
    )

plt.title("8x8 Chessboard Grid (Bresenham's Line Algorithm)")
plt.xlim(-0.5, size + 0.5)
plt.ylim(-0.5, size + 0.5)
plt.gca().set_aspect('equal', adjustable='box')
plt.xticks(range(size + 1))
plt.yticks(range(size + 1))
plt.show()

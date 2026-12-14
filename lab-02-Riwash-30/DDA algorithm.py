import math
import matplotlib.pyplot as plt

def round_half_up(v):
    return int(math.floor(v + 0.5))

def dda(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1

    steps = max(abs(dx), abs(dy))

    if steps == 0:
        return [(x1, y1)]

    x_inc = dx / steps
    y_inc = dy / steps

    x = x1
    y = y1

    pts = []

    for i in range(steps + 1):
        p = round_half_up(x)
        q = round_half_up(y)

        pts.append((p, q))

        x += x_inc
        y += y_inc

    return pts


def plot_line(pts, x1, y1, x2, y2):
    x_points = [p[0] for p in pts]
    y_points = [p[1] for p in pts]

    plt.plot(x_points, y_points, 'ro-')

    plt.title("DDA Line Drawing Algorithm")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")

    plt.grid(True)
    plt.axis('equal')
    plt.show()


x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))
x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))

pts = dda(x1, y1, x2, y2)

plot_line(pts, x1, y1, x2, y2)

print("X and Y coordinates:")

for p, q in pts:
    print(p, q)


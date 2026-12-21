import math
import matplotlib.pyplot as plt


def round_half_up(v):
    return int(math.floor(v + 0.5))


def dda(x1, y1, x2, y2):
    pts = []
    dx = x2 - x1
    dy = y2 - y1
    if abs(dx) > abs(dy):
        steps = abs(dx)
    else:
        steps = abs(dy)
    if steps == 0:
        return [(x1, y1)]
    xinc = dx / steps
    yinc = dy / steps

    x = x1
    y = y1
    for i in range(steps + 1):
        pts.append((round_half_up(x), round_half_up(y)))
        x += xinc
        y += yinc
    return pts


def plot_line(x1, y1, x2, y2):
    p = [points[0] for points in pts]
    q = [points[1] for points in pts]
    plt.plot(p, q, "ro-")
    plt.title("DDA Line Drawing Algorithm")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.grid(True)
    plt.show()


x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))
x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))

pts = dda(x1, y1, x2, y2)
plot_line(x1, y1, x2, y2)
p = [points[0] for points in pts]
q = [points[1] for points in pts]

print(f"{'X':<4}{'Y':<5}{'Plot(X,Y)'}")
for x, y in zip(p, q):
    print(f"{x:<4}{y:<5}({x},{y})")

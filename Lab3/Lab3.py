#Draw the same set of lines with both DDA and BLD algorithms and compare their visual differences
import matplotlib.pyplot as plt

def dda_line(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    steps = max(abs(dx), abs(dy))
    x_inc = dx / steps
    y_inc = dy / steps
    x, y = float(x1), float(y1)
    xs, ys = [], []
    for _ in range(steps + 1):
        xs.append(round(x))
        ys.append(round(y))
        x += x_inc
        y += y_inc
    return xs, ys

def bld_line(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    lx = 1 if x2 > x1 else -1
    ly = 1 if y2 > y1 else -1
    x, y = x1, y1
    xs, ys = [x], [y]
    if dx > dy:
        p = 2 * dy - dx
        for _ in range(dx):
            x += lx
            if p < 0:
                p += 2 * dy
            else:
                y += ly
                p += 2 * (dy - dx)
            xs.append(x)
            ys.append(y)
    else:
        p = 2 * dx - dy
        for _ in range(dy):
            y += ly
            if p < 0:
                p += 2 * dx
            else:
                x += lx
                p += 2 * (dx - dy)
            xs.append(x)
            ys.append(y)
    return xs, ys

lines = [
    (10, 10, 90, 30),
    (10, 20, 40, 90),
    (10, 40, 90, 80),
    (10, 95, 90, 95)
]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5))

for x1, y1, x2, y2 in lines:
    xs, ys = dda_line(x1, y1, x2, y2)
    ax1.scatter(xs, ys, s=8, color='orange')
ax1.set_title("DDA Algorithm")
ax1.set_aspect('equal')
ax1.grid(True)

for x1, y1, x2, y2 in lines:
    xs, ys = bld_line(x1, y1, x2, y2)
    ax2.scatter(xs, ys, s=8, color='teal')
ax2.set_title("Bresenham's Line Algorithm (BLD)")
ax2.set_aspect('equal')
ax2.grid(True)

plt.tight_layout()
plt.show()

#Draw an outline of a chess board using BLD algorithm
import matplotlib.pyplot as plt

def bld_line(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    lx = 1 if x2 > x1 else -1
    ly = 1 if y2 > y1 else -1
    x, y = x1, y1
    xs, ys = [x], [y]
    if dx > dy:
        p = 2 * dy - dx
        for _ in range(dx):
            x += lx
            if p < 0:
                p += 2 * dy
            else:
                y += ly
                p += 2 * (dy - dx)
            xs.append(x)
            ys.append(y)
    else:
        p = 2 * dx - dy
        for _ in range(dy):
            y += ly
            if p < 0:
                p += 2 * dx
            else:
                x += lx
                p += 2 * (dx - dy)
            xs.append(x)
            ys.append(y)
    return xs, ys

square_size = 20
board_size = square_size * 8

plt.figure(figsize=(6, 6))
for i in range(9):
    hx, hy = bld_line(0, i * square_size, board_size, i * square_size)
    plt.scatter(hx, hy, s=4, color='black')

    vx, vy = bld_line(i * square_size, 0, i * square_size, board_size)
    plt.scatter(vx, vy, s=4, color='black')

plt.title("Chessboard Outline using Bresenham's Algorithm")
plt.gca().set_aspect('equal')
plt.axis('off')
plt.show()

#Create an animated version where pixels appear one by one with a small delay.
import matplotlib.pyplot as plt

def bld_line(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    lx = 1 if x2 > x1 else -1
    ly = 1 if y2 > y1 else -1
    x, y = x1, y1
    points = [(x, y)]
    if dx > dy:
        p = 2 * dy - dx
        for _ in range(dx):
            x += lx
            if p < 0:
                p += 2 * dy
            else:
                y += ly
                p += 2 * (dy - dx)
            points.append((x, y))
    else:
        p = 2 * dx - dy
        for _ in range(dy):
            y += ly
            if p < 0:
                p += 2 * dx
            else:
                x += lx
                p += 2 * (dx - dy)
            points.append((x, y))
    return points

points = bld_line(2, 2, 45, 30)

plt.ion()
fig, ax = plt.subplots(figsize=(6, 5))
ax.set_xlim(0, 50)
ax.set_ylim(0, 35)
ax.set_title("Animated Bresenham's Line Drawing")
ax.set_aspect('equal')
ax.grid(True)

for x, y in points:
    ax.scatter(x, y, s=25, color='green')
    plt.pause(0.05)

plt.ioff()
plt.show()

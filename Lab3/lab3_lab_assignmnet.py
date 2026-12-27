#Draw the same set of lines with both DDA and BLD algorithms and compare their visual 
differences. 
import matplotlib.pyplot as plt

# DDA Algorithm
def dda(x1, y1, x2, y2):
    points = []

    dx = x2 - x1
    dy = y2 - y1

    steps = max(abs(dx), abs(dy))

    x_inc = dx / steps
    y_inc = dy / steps

    x = x1
    y = y1

    for i in range(steps + 1):
        points.append((round(x), round(y)))
        x += x_inc
        y += y_inc

    return points


# Bresenham Line Drawing Algorithm
def bld(x1, y1, x2, y2):
    points = []

    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    x, y = x1, y1

    if dx >= dy:
        p = 2 * dy - dx

        for i in range(dx + 1):
            points.append((x, y))

            x += sx

            if p >= 0:
                y += sy
                p -= 2 * dx

            p += 2 * dy

    else:
        p = 2 * dx - dy

        for i in range(dy + 1):
            points.append((x, y))

            y += sy

            if p >= 0:
                x += sx
                p -= 2 * dy

            p += 2 * dx

    return points


# Lines to draw
lines = [
    (2, 3, 12, 8),
    (2, 2, 8, 12),
    (2, 10, 12, 10)
]

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

for x1, y1, x2, y2 in lines:

    # DDA
    points = dda(x1, y1, x2, y2)
    x, y = zip(*points)
    axes[0].scatter(x, y)

    # BLD
    points = bld(x1, y1, x2, y2)
    x, y = zip(*points)
    axes[1].scatter(x, y)

axes[0].set_title("DDA Algorithm")
axes[1].set_title("Bresenham Line Drawing Algorithm")

for ax in axes:
    ax.set_xlabel("X-axis")
    ax.set_ylabel("Y-axis")
    ax.set_xticks(range(15))
    ax.set_yticks(range(15))
    ax.grid(True)
    ax.set_aspect("equal")

plt.show()




#Draw an outline of a chess board using BLD algorithm. 
import matplotlib.pyplot as plt

def bld(x1, y1, x2, y2):

    points = []

    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    x, y = x1, y1

    if dx >= dy:
        p = 2 * dy - dx

        for i in range(dx + 1):
            points.append((x, y))
            x += sx

            if p >= 0:
                y += sy
                p -= 2 * dx

            p += 2 * dy

    else:
        p = 2 * dx - dy

        for i in range(dy + 1):
            points.append((x, y))
            y += sy

            if p >= 0:
                x += sx
                p -= 2 * dy

            p += 2 * dx

    return points


plt.figure(figsize=(6, 6))

# Draw 8x8 chessboard grid
for i in range(9):

    # Horizontal lines
    points = bld(0, i, 8, i)
    x, y = zip(*points)
    plt.scatter(x, y, color='black', s=15)

    # Vertical lines
    points = bld(i, 0, i, 8)
    x, y = zip(*points)
    plt.scatter(x, y, color='black', s=15)

plt.title("Chessboard Outline Using BLD Algorithm")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")

plt.xticks(range(9))
plt.yticks(range(9))
plt.grid(True)
plt.gca().set_aspect('equal')

plt.show()




#Create an animated version where pixels appear one by one with a small delay. 
import matplotlib.pyplot as plt
import time

def bld(x1, y1, x2, y2):

    points = []

    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    x, y = x1, y1

    if dx >= dy:
        p = 2 * dy - dx

        for i in range(dx + 1):
            points.append((x, y))
            x += sx

            if p >= 0:
                y += sy
                p -= 2 * dx

            p += 2 * dy

    else:
        p = 2 * dx - dy

        for i in range(dy + 1):
            points.append((x, y))
            y += sy

            if p >= 0:
                x += sx
                p -= 2 * dy

            p += 2 * dx

    return points


# Generate pixels
points = bld(2, 2, 15, 10)

plt.ion()

fig, ax = plt.subplots(figsize=(6, 6))

ax.set_xlim(0, 18)
ax.set_ylim(0, 13)

ax.set_xticks(range(19))
ax.set_yticks(range(14))

ax.grid(True)
ax.set_aspect('equal')

ax.set_title("Animated BLD Line Drawing")

# Display pixels one by one
for x, y in points:

    ax.scatter(x, y, color='blue', s=40)

    plt.pause(0.2)

plt.ioff()
plt.show()

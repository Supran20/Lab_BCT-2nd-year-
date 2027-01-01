#user enters the centre and radius; the program prints a table of the points and plots the circle
import matplotlib.pyplot as plt
def midpoint_circle(r):
    x, y = 0, r
    p = 1 - r                      
    steps = [(0, p, (x, y))]
    while x < y:
        x += 1
        if p < 0:                 
            p = p + 2 * x + 1
        else:                      
            y -= 1
            p = p + 2 * x - 2 * y + 1
        steps.append((len(steps), p, (x, y)))
    return steps
 
 
def symmetric_points(xc, yc, x, y):
    pts = [(x, y), (y, x), (-x, y), (-y, x),
           (x, -y), (y, -x), (-x, -y), (-y, -x)]
    return {(xc + a, yc + b) for a, b in pts}
 
 
xc = int(input("Enter xc: "))
yc = int(input("Enter yc: "))
r = int(input("Enter radius r: "))
 
steps = midpoint_circle(r)
 
print("Step    p    (x, y)")
for k, p, (x, y) in steps:
    print(f"{k:<7} {p:<4} ({x}, {y})")
 
pixels = set()
for _, _, (x, y) in steps:
    pixels |= symmetric_points(xc, yc, x, y)
print("Total pixels plotted:", len(pixels))
 
xs = [px for px, py in pixels]
ys = [py for px, py in pixels]
plt.figure(figsize=(5, 5))
plt.scatter(xs, ys, color="tab:blue")
plt.scatter([xc], [yc], color="red", marker="x", label="centre")
plt.title("Mid-Point Circle Algorithm")
plt.xlabel("X")
plt.ylabel("Y")
plt.grid(True)
plt.axis("equal")
plt.legend()
plt.show()

#Growing circle animation
import matplotlib.pyplot as plt 
def circle_points(xc, yc, r):
    """Return the set of pixels of a circle using the mid-point algorithm."""
    x, y = 0, r
    p = 1 - r
    pts = set()
    while True:
        for a, b in [(x, y), (y, x), (-x, y), (-y, x),
                     (x, -y), (y, -x), (-x, -y), (-y, -x)]:
            pts.add((xc + a, yc + b))
        if x >= y:
            break
        x += 1
        if p < 0:
            p = p + 2 * x + 1
        else:
            y -= 1
            p = p + 2 * x - 2 * y + 1
    return pts

import matplotlib.pyplot as plt
xc = int(input("Enter xc: "))
yc = int(input("Enter yc: "))
R = int(input("Enter maximum radius: "))
print("Frame   r    p0    Pixels")
for r in range(1, R + 1):
    print(f"{r:<7} {r:<4} {1 - r:<5} {len(circle_points(xc, yc, r))}")
plt.ion()
fig, ax = plt.subplots(figsize=(5, 5))
for r in range(1, R + 1):
    pts = circle_points(xc, yc, r)
    ax.clear()
    ax.scatter([px for px, py in pts], [py for px, py in pts], color="tab:blue")
    ax.set_xlim(xc - R - 1, xc + R + 1)
    ax.set_ylim(yc - R - 1, yc + R + 1)
    ax.set_aspect("equal")
    ax.grid(True)
    ax.set_title(f"Growing circle: r = {r}")
    plt.pause(0.4)
plt.ioff()
plt.show()


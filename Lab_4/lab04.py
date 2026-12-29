#midpoint circle algorithm
import matplotlib.pyplot as plt


def midpoint_circle(xc, yc, r):
    # Step 4: Initialize x0 and y0 centered at origin
    x = 0
    y = r

    # Step 5: Calculate initial decision parameter
    p = (5 / 4) - r

    pts = []

    # Step 10: Repeat until x >= y
    while x < y:
        # Step 7, 8 & 9: 8-way symmetry shifted by (xc, yc)
        pts.append((x + xc, y + yc))
        pts.append((-x + xc, y + yc))
        pts.append((x + xc, -y + yc))
        pts.append((-x + xc, -y + yc))
        pts.append((y + xc, x + yc))
        pts.append((-y + xc, x + yc))
        pts.append((y + xc, -x + yc))
        pts.append((-y + xc, -x + yc))

        # Step 6: Update x, y, and decision parameter p
        if p < 0:
            x = x + 1
            p = p + 2 * x + 1
        else:
            x = x + 1
            y = y - 1
            p = p + 2 * x - 2 * y + 1

    # Plot final octant boundary point when x == y
    if x == y:
        pts.append((x + xc, y + yc))
        pts.append((-x + xc, y + yc))
        pts.append((x + xc, -y + yc))
        pts.append((-x + xc, -y + yc))

    return pts


def plot_circle(pts, xc, yc, r):
    x_vals = []
    y_vals = []

    for pt in pts:
        x_vals.append(pt[0])
        y_vals.append(pt[1])

    plt.scatter(x_vals, y_vals, color="blue")
    plt.scatter([xc], [yc], color="red")
    plt.title("Midpoint Circle Drawing Algorithm")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.grid(True)
    plt.axis("equal")
    plt.show()


# Step 3: Read values of xc, yc, r
xc = int(input("Enter center xc: "))
yc = int(input("Enter center yc: "))
r = int(input("Enter radius r: "))

points = midpoint_circle(xc, yc, r)
print("Calculated Circle Points:", points)
plot_circle(points, xc, yc, r)

#ripple radar effect
import matplotlib.pyplot as plt


def midpoint_circle(xc, yc, r):
    x = 0
    y = r
    p = (5 / 4) - r
    pts = []

    while x < y:
        pts.append((x + xc, y + yc))
        pts.append((-x + xc, y + yc))
        pts.append((x + xc, -y + yc))
        pts.append((-x + xc, -y + yc))
        pts.append((y + xc, x + yc))
        pts.append((-y + xc, x + yc))
        pts.append((y + xc, -x + yc))
        pts.append((-y + xc, -x + yc))

        if p < 0:
            x = x + 1
            p = p + 2 * x + 1
        else:
            x = x + 1
            y = y - 1
            p = p + 2 * x - 2 * y + 1

    if x == y:
        pts.append((x + xc, y + yc))
        pts.append((-x + xc, y + yc))
        pts.append((x + xc, -y + yc))
        pts.append((-x + xc, -y + yc))

    return pts


def plot_ripple(xc, yc, max_r, step):
    plt.scatter([xc], [yc], color="red")

    # Draw multiple concentric circles
    for r in range(step, max_r + 1, step):
        pts = midpoint_circle(xc, yc, r)
        x_vals = []
        y_vals = []
        for pt in pts:
            x_vals.append(pt[0])
            y_vals.append(pt[1])
        plt.scatter(x_vals, y_vals, s=10)

    plt.title("Ripple / Radar Effect (Concentric Circles)")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.grid(True)
    plt.axis("equal")
    plt.show()


xc = int(input("Enter center xc: "))
yc = int(input("Enter center yc: "))
max_r = int(input("Enter maximum radius: "))
step = int(input("Enter gap between ripples: "))

plot_ripple(xc, yc, max_r, step)

#growing circle animation
import matplotlib.pyplot as plt


def midpoint_circle(xc, yc, r):
    x = 0
    y = r
    p = (5 / 4) - r
    pts = []

    while x < y:
        pts.append((x + xc, y + yc))
        pts.append((-x + xc, y + yc))
        pts.append((x + xc, -y + yc))
        pts.append((-x + xc, -y + yc))
        pts.append((y + xc, x + yc))
        pts.append((-y + xc, x + yc))
        pts.append((y + xc, -x + yc))
        pts.append((-y + xc, -x + yc))

        if p < 0:
            x = x + 1
            p = p + 2 * x + 1
        else:
            x = x + 1
            y = y - 1
            p = p + 2 * x - 2 * y + 1

    if x == y:
        pts.append((x + xc, y + yc))
        pts.append((-x + xc, y + yc))
        pts.append((x + xc, -y + yc))
        pts.append((-x + xc, -y + yc))

    return pts


def animate_growing_circle(xc, yc, max_r):
    for r in range(1, max_r + 1):
        plt.clf()  # Clear previous frame

        pts = midpoint_circle(xc, yc, r)
        x_vals = []
        y_vals = []
        for pt in pts:
            x_vals.append(pt[0])
            y_vals.append(pt[1])

        plt.scatter(x_vals, y_vals, color="blue", s=15)
        plt.scatter([xc], [yc], color="red")

        # Keep axes fixed so the circle visibly grows
        plt.xlim(xc - max_r - 5, xc + max_r + 5)
        plt.ylim(yc - max_r - 5, yc + max_r + 5)
        plt.gca().set_aspect("equal")
        plt.grid(True)
        plt.title("Growing Circle Animation")
        plt.pause(0.1)  # Pause briefly between frames

    plt.show()


xc = int(input("Enter center xc: "))
yc = int(input("Enter center yc: "))
max_r = int(input("Enter maximum radius: "))

animate_growing_circle(xc, yc, max_r)

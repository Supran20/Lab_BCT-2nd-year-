# MID POINT CIRCLE THEOREM 
import matplotlib.pyplot as plt


def midpoint_circle(xc, yc, r):
    # Step 4: Initialize starting point (circle centered at origin)
    x, y = 0, r

    # Step 5: Calculate initial decision parameter
    p = 5 / 4 - r

    points = []


    # Step 10: Repeat steps 6 to 9 until x >= y
    while x < y:
        # Step 6: Check decision parameter
        if p < 0:
            x = x + 1
            y = y
            p = p + 2 * x + 1
        else:
            x = x + 1
            y = y - 1
            p = p + 2 * x - 2 * y + 1

        # Step 7, 8 & 9: Symmetry in all 8 octants translated by (xc, yc)
        points.extend([
            (x + xc, y + yc),
            (-x + xc, y + yc),
            (x + xc, -y + yc),
            (-x + xc, -y + yc),
            (y + xc, x + yc),
            (-y + xc, x + yc),
            (y + xc, -x + yc),
            (-y + xc, -x + yc),
        ])

    return points


# --- Ask user for values ---
xc = int(input("Enter xc: "))
yc = int(input("Enter yc: "))
r = int(input("Enter r: "))

# Call the function and print result
points = midpoint_circle(xc, yc, r)
print("Plotted Points:", points)

# Plot the circle visually using matplotlib
x_vals = [pt[0] for pt in points]
y_vals = [pt[1] for pt in points]

plt.scatter(x_vals, y_vals, marker="o", color="blue")
plt.title("Midpoint Circle Drawing Algorithm")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.axis("equal")
plt.show()


#GROWING CIRCLE ANIMATION
import matplotlib.pyplot as plt


def midpoint_circle(xc, yc, r):
    # Step 4: Initialize starting point (circle centered at origin)
    x, y = 0, r

    # Step 5: Calculate initial decision parameter
    p = 5 / 4 - r

    points = []


    # Step 10: Repeat steps 6 to 9 until x >= y
    while x < y:
        # Step 6: Check decision parameter
        if p < 0:
            x = x + 1
            y = y
            p = p + 2 * x + 1
        else:
            x = x + 1
            y = y - 1
            p = p + 2 * x - 2 * y + 1

        # Step 7, 8 & 9: Symmetry in all 8 octants translated by (xc, yc)
        points.extend([
            (x + xc, y + yc),
            (-x + xc, y + yc),
            (x + xc, -y + yc),
            (-x + xc, -y + yc),
            (y + xc, x + yc),
            (-y + xc, x + yc),
            (y + xc, -x + yc),
            (-y + xc, -x + yc),
        ])

    return points


# --- Ask user for values ---
xc = int(input("Enter xc: "))
yc = int(input("Enter yc: "))
r = int(input("Enter r: "))

# Call the function and print result
points = midpoint_circle(xc, yc, r)
print("Plotted Points:", points)

# Plot the circle visually using matplotlib
x_vals = [pt[0] for pt in points]
y_vals = [pt[1] for pt in points]

plt.scatter(x_vals, y_vals, marker="o", color="blue")
plt.title("Midpoint Circle Drawing Algorithm")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.axis("equal")
plt.show()


# --- Growing circle animation (for Jupyter Notebook) ---
from matplotlib.animation import FuncAnimation
from IPython.display import HTML, display

fig, ax = plt.subplots(figsize=(6, 6))
ax.set_xlim(xc - r - 1, xc + r + 1)
ax.set_ylim(yc - r - 1, yc + r + 1)
ax.set_aspect("equal")
ax.grid(True)
ax.set_title("Growing Circle")
dots = ax.scatter([], [], color="blue")


def update(radius):
    # Add the 4 end points that midpoint_circle() skips
    ends = [(xc, yc + radius), (xc, yc - radius),
            (xc + radius, yc), (xc - radius, yc)]
    dots.set_offsets(midpoint_circle(xc, yc, radius) + ends)
    ax.set_title(f"Growing Circle (r = {radius})")
    return (dots,)


ani = FuncAnimation(fig, update, frames=range(1, r + 1), interval=200)
plt.close(fig)  # avoids an extra still image
display(HTML(ani.to_jshtml()))

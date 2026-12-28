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
        points.extend(
            [
                (x + xc, y + yc),
                (-x + xc, y + yc),
                (x + xc, -y + yc),
                (-x + xc, -y + yc),
                (y + xc, x + yc),
                (-y + xc, x + yc),
                (y + xc, -x + yc),
                (-y + xc, -x + yc),
            ]
        )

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

import matplotlib.pyplot as plt


def midpoint_circle(xc, yc, r):
    x, y = 0, r

    p = 5 / 4 - r

    points = []

    while x < y:
        if p < 0:
            x = x + 1
            y = y
            p = p + 2 * x + 1
        else:
            x = x + 1
            y = y - 1
            p = p + 2 * x - 2 * y + 1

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


xc = int(input("Enter xc: "))
yc = int(input("Enter yc: "))
r = int(input("Enter r: "))

points = midpoint_circle(xc, yc, r)
print("Plotted Points:", points)

x_vals = [pt[0] for pt in points]
y_vals = [pt[1] for pt in points]

plt.scatter(x_vals, y_vals, marker="o", color="blue")
plt.title("Midpoint Circle Drawing Algorithm")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.axis("equal")
plt.show()

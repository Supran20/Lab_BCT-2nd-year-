import matplotlib.pyplot as plt

xc = int(input("Enter centre x: "))
yc = int(input("Enter centre y: "))
rx = int(input("Enter rx: "))
ry = int(input("Enter ry: "))

xs, ys = [], []

def plot_points(x, y):
    for sx in (1, -1):
        for sy in (1, -1):
            xs.append(xc + sx * x)
            ys.append(yc + sy * y)
    print(f"{xc + x}\t{yc + y}")

x, y = 0, ry
a, b = rx * rx, ry * ry
print("x\ty")
plot_points(x, y)

# Region 1
p1 = b - a * ry + a / 4
while b * x < a * y:
    x += 1
    if p1 < 0:
        p1 += 2 * b * x + b
    else:
        y -= 1
        p1 += 2 * b * x - 2 * a * y + b
    plot_points(x, y)

# Region 2
p2 = b * (x + 0.5) ** 2 + a * (y - 1) ** 2 - a * b
while y > 0:
    y -= 1
    if p2 > 0:
        p2 += a - 2 * a * y
    else:
        x += 1
        p2 += 2 * b * x - 2 * a * y + a
    plot_points(x, y)

plt.plot(xs, ys, "s")
plt.title("Mid-point Ellipse")
plt.axis("equal")
plt.show()

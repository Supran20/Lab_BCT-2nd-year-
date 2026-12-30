import matplotlib.pyplot as plt

xc = int(input("Enter centre x: "))
yc = int(input("Enter centre y: "))
r = int(input("Enter radius: "))

xs, ys = [], []

def plot_points(x, y):
    for a, b in [(x, y), (y, x)]:
        for sx in (1, -1):
            for sy in (1, -1):
                xs.append(xc + sx * a)
                ys.append(yc + sy * b)

x, y = 0, r
p = 1 - r
plot_points(x, y)
print("x\ty")
print(f"{xc + x}\t{yc + y}")

while x < y:
    x += 1
    if p < 0:
        p += 2 * x + 1
    else:
        y -= 1
        p += 2 * x - 2 * y + 1
    plot_points(x, y)
    print(f"{xc + x}\t{yc + y}")

plt.plot(xs, ys, "s")
plt.title("Mid-point Circle")
plt.axis("equal")
plt.show()

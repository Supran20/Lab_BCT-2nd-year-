import matplotlib.pyplot as plt

x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))
x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))

dx, dy = abs(x2 - x1), abs(y2 - y1)
lx = 1 if x2 > x1 else -1
ly = 1 if y2 > y1 else -1
x, y = x1, y1
xs, ys = [x], [y]

steep = dy > dx
if steep:
    p = 2 * dx - dy
else:
    p = 2 * dy - dx

print("x\ty")
print(f"{x}\t{y}")
for i in range(max(dx, dy)):
    if steep:
        y += ly
        if p < 0:
            p += 2 * dx
        else:
            x += lx
            p += 2 * dx - 2 * dy
    else:
        x += lx
        if p < 0:
            p += 2 * dy
        else:
            y += ly
            p += 2 * dy - 2 * dx
    print(f"{x}\t{y}")
    xs.append(x)
    ys.append(y)

plt.plot(xs, ys, "s")
plt.title("Bresenham Line")
plt.axis("equal")
plt.show()

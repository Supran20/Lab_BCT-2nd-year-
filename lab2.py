import math
import matplotlib.pyplot as plt

x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))
x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))

dx = x2 - x1
dy = y2 - y1
steps = max(abs(dx), abs(dy))
xinc = dx / steps if steps else 0
yinc = dy / steps if steps else 0

x, y = x1, y1
xs, ys = [], []
print("Step\tx\ty")
for i in range(steps + 1):
    px = math.floor(x + 0.5)
    py = math.floor(y + 0.5)
    print(f"{i}\t{px}\t{py}")
    xs.append(px)
    ys.append(py)
    x += xinc
    y += yinc

plt.plot(xs, ys, "s")
plt.title("DDA Line")
plt.axis("equal")
plt.show()

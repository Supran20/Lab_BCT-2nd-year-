import math
import matplotlib as plt

def round_half_up(v):
    return int(math.floor(v + 0.5))


def dda(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1

    steps = max(abs(dx), abs(dy))

    if steps == 0:
        print("Both points are same")
        return [(x1, y1)]

    xinc = dx / steps
    yinc = dy / steps

    print("\ndx =", dx, "dy =", dy, "steps =", steps)
    print("xinc =", xinc, "yinc =", yinc)

    print("\nDDA Calculation Table")
    print("-" * 45)
    print("k", "x", "y", "Plot Point", sep="\t")
    print("-" * 45)

    x,y = x1,y1

    points = []

    for k in range(steps + 1):

        px = round_half_up(x)
        py = round_half_up(y)

        points.append((px, py))

        print(k, round(x, 3), round(y, 3),
              (px, py), sep="\t")

        x = x + xinc
        y = y + yinc

    return points


def plot_line(pts, x1, y1, x2, y2):

    p = [point[0] for point in pts]
    q = [point[1] for point in pts]

    plt.plot(p, q, marker='o', label="DDA Line")
    plt.scatter(p, q, color='red')

    plt.title("DDA Line Drawing Algorithm")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")

    plt.xticks(range(min(x1, x2)-1, max(x1, x2)+2))
    plt.yticks(range(min(y1, y2)-1, max(y1, y2)+2))

    plt.grid(True)
    plt.legend()
    plt.axis("equal")

    plt.show()


print("DDA Line Drawing Algorithm")
print("---------------------------")

x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))

x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))

pts = dda(x1, y1, x2, y2)

p = [point[0] for point in pts]
q = [point[1] for point in pts]

print("\nP =", p)
print("Q =", q)

plot_line(pts, x1, y1, x2, y2)

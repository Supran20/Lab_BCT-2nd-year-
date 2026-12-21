import matplotlib.pyplot as plt

def bresenham(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    sx = 1 if x2 >= x1 else -1
    sy = 1 if y2 >= y1 else -1
    x, y = x1, y1
    steps = []

    if dx >= dy:
        p = 2 * dy - dx
        for k in range(dx + 1):
            steps.append((k, "-" if k == 0 else p, x, y))
            if p < 0:
                p += 2 * dy
            else:
                y += sy
                p += 2 * (dy - dx)
            x += sx
    else:
        p = 2 * dx - dy
        for k in range(dy + 1):
            steps.append((k, "-" if k == 0 else p, x, y))
            if p < 0:
                p += 2 * dx
            else:
                x += sx
                p += 2 * (dx - dy)
            y += sy

    return steps

def print_table(steps):
    print("Step\tp\t(x, y)")
    for k, p, x, y in steps:
        print(f"{k}\t{p}\t({x}, {y})")

def plot_graph(steps):
    xs = [row[2] for row in steps]
    ys = [row[3] for row in steps]

    plt.plot(xs, ys, marker="o")
    plt.title("Bresenham's Line Algorithm")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.grid(True)
    plt.show()

x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))
x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))

data = bresenham(x1, y1, x2, y2)
print_table(data)
plot_graph(data)

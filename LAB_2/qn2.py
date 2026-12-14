import math
import matplotlib.pyplot as plt


def pixel(val: float) -> int:
    frac = val - math.floor(val)
    return math.floor(val) if frac < 0.5 else math.ceil(val)


def logic(x1: int, y1: int, x2: int, y2: int):
    dx = x2 - x1
    dy = y2 - y1

    step = abs(dx) if abs(dx) > abs(dy) else abs(dy)
    if step == 0:
        return [(pixel(x1), pixel(y1))]

    x_inc = dx / step
    y_inc = dy / step

    x = float(x1)
    y = float(y1)
    points = []

    for _ in range(step + 1):
        points.append((pixel(x), pixel(y)))
        x += x_inc
        y += y_inc

    return points


if __name__ == "__main__":
    result = logic(2, 1, 5, 9)
    print("Rasterized pixels:", result)

    xs = [p[0] for p in result]
    ys = [p[1] for p in result]

    plt.figure(figsize=(6, 6))
    plt.plot([1, 9], [2, 5], linestyle="--", label="Line (2,1) to (5,9)")
    plt.scatter(xs, ys, marker="s", s=120, label="Pixels")
    plt.grid(True)
    plt.xticks(range(0, 11))
    plt.yticks(range(0, 7))
    plt.legend()
    plt.gca().set_aspect("equal", adjustable="box")
    plt.show()
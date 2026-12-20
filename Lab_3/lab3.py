#bresenham's algorithm

import matplotlib.pyplot as plt


def bresenham_line(x1, y1, x2, y2):
    # Lists to store coordinates for plotting
    x_points = []
    y_points = []

    # Step 1: Calculate dx and dy
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    # Step 2: Determine step direction (+1 or -1)
    sx = 1 if x2 >= x1 else -1
    sy = 1 if y2 >= y1 else -1

    # Step 3: Initial decision parameter (p0) for |m| < 1
    p = 2 * dy - dx

    x, y = x1, y1

    print(f"{'Step':<6} {'p':<8} {'Next Pixel (x, y)'}")
    print("-" * 32)

    # Step 4: Loop dx times to plot all points
    for step in range(dx + 1):
        x_points.append(x)
        y_points.append(y)
        print(f"{step:<6} {p:<8} ({x}, {y})")

        # Update coordinates and decision parameter
        if p < 0:
            x += sx
            p = p + 2 * dy
        else:
            x += sx
            y += sy
            p = p + 2 * dy - 2 * dx

    return x_points, y_points


# Example usage
x1, y1 = 2, 3
x2, y2 = 10, 8

x_vals, y_vals = bresenham_line(x1, y1, x2, y2)

# Plotting the rasterized points
plt.plot(x_vals, y_vals, marker="s", markersize=8, color="blue", linestyle="-")
plt.title(f"Bresenham's Line Drawing ({x1},{y1}) to ({x2},{y2})")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.xticks(range(min(x_vals) - 1, max(x_vals) + 2))
plt.yticks(range(min(y_vals) - 1, max(y_vals) + 2))
plt.show()

#chess
import matplotlib.pyplot as plt
import numpy as np

# Build an 8x8 grid alternating between 0 and 1
board = np.zeros((8, 8), dtype=int)
board[1::2, ::2] = 1
board[::2, 1::2] = 1

plt.figure(figsize=(6, 6))
plt.imshow(board, cmap="binary", origin="lower")

plt.title("8x8 Chessboard")
plt.show()


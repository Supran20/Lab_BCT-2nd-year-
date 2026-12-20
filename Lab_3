##BLA algorithm 

import matplotlib.pyplot as plt

def bresenham_line(x1, y1, x2, y2):
    # Step 4: Calculate absolute differences
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    # Step 5: Determine horizontal step direction (lx)
    lx = 1 if x2 > x1 else -1

    # Step 6: Determine vertical step direction (ly)
    ly = 1 if y2 > y1 else -1

    # Step 7: Initialize starting point
    x, y = x1, y1
    points = [(x, y)]

    # Step 8: Check slope condition
    if dx >= dy:
        # Gentle slope (|m| <= 1)
        p = 2 * dy - dx
        for _ in range(dx):
            if p < 0:
                x = x + lx
                p = p + 2 * dy
            else:
                x = x + lx
                y = y + ly
                p = p + 2 * dy - 2 * dx
            points.append((x, y))
    else:
        # Steep slope (|m| > 1)
        p = 2 * dx - dy
        for _ in range(dy):
            if p < 0:
                y = y + ly
                p = p + 2 * dx
            else:
                x = x + lx
                y = y + ly
                p = p + 2 * dx - 2 * dy
            points.append((x, y))

    return points


# --- Ask user for values ---
x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))
x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))

# Call the function and print result
points = bresenham_line(x1, y1, x2, y2)
print("Plotted Points:", points)

# Plot the line visually using matplotlib
x_vals = [pt[0] for pt in points]
y_vals = [pt[1] for pt in points]

plt.plot(x_vals, y_vals, marker='o', color='blue')
plt.title("Bresenham's Line Drawing Algorithm")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.show()

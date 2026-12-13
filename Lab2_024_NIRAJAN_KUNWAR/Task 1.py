
# Question 1: Consider a line from (1, 2) to (9, 5). Using simple DDA algorithm rasterize this line using the DDA line drawing algorithm.

def round_coord(val):
    return int(val + 0.5)

def draw_line_dda(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1

    steps = max(abs(dx), abs(dy))

    if steps == 0:
        print(f"({x1}, {y1})")
        return

    x_inc = dx / steps
    y_inc = dy / steps

    x, y = x1, y1

    for _ in range(steps + 1):
        print(f"({round_coord(x)}, {round_coord(y)})")
        x += x_inc
        y += y_inc

print("DDA Line: (1, 2) to (9, 5)")
draw_line_dda(1, 2, 9, 5)


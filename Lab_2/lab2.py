
# Question 1:
# Consider a line from (1, 2) to (9, 5).
# Rasterize this line using the DDA line drawing algorithm.

def round_coord(val):
    return int(val + 0.5)

def draw_line_dda(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    steps = max(abs(dx), abs(dy))
    x_inc = dx / steps
    y_inc = dy / steps
    x, y = x1, y1
    for _ in range(steps + 1):
        print(f"({round_coord(x)}, {round_coord(y)})")
        x += x_inc
        y += y_inc

print("DDA Line: (1, 2) to (9, 5)")
draw_line_dda(1, 2, 9, 5)


# Question 2:
# Consider a line from (2, 1) to (5, 9).
# Rasterize this line using the DDA line drawing algorithm.


def round_coord(val):
    return int(val + 0.5)

def draw_line_dda(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    steps = max(abs(dx), abs(dy))
    x_inc = dx / steps
    y_inc = dy / steps
    x, y = x1, y1
    for _ in range(steps + 1):
        print(f"({round_coord(x)}, {round_coord(y)})")
        x += x_inc
        y += y_inc

print("DDA Line: (2, 1) to (5, 9)")
draw_line_dda(2, 1, 5, 9)


# Question 3:
# Consider a line from (1, 6) to (9, 2).
# Rasterize this line using the DDA line drawing algorithm.

def round_coord(val):
    return int(val + 0.5)

def draw_line_dda(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    steps = max(abs(dx), abs(dy))
    x_inc = dx / steps
    y_inc = dy / steps
    x, y = x1, y1
    for _ in range(steps + 1):
        print(f"({round_coord(x)}, {round_coord(y)})")
        x += x_inc
        y += y_inc

print("DDA Line: (1, 6) to (9, 2)")
draw_line_dda(1, 6, 9, 2)


# Question 4:
# Consider a line from (2, 4) to (9, 4).
# Rasterize this line using the DDA line drawing algorithm.

def round_coord(val):
    return int(val + 0.5)

def draw_line_dda(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    steps = max(abs(dx), abs(dy))
    x_inc = dx / steps
    y_inc = dy / steps
    x, y = x1, y1
    for _ in range(steps + 1):
        print(f"({round_coord(x)}, {round_coord(y)})")
        x += x_inc
        y += y_inc

print("DDA Line: (2, 4) to (9, 4)")
draw_line_dda(2, 4, 9, 4)

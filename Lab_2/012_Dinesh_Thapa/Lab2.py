#1 Consider a line (1, 2) to (9, 5). Using the simple DDA algorithm, rasterize this line.
def round_pixel(value):
    return int(value + 0.5)

def dda_line(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    steps = max(abs(dx), abs(dy))
    x_inc = dx / steps
    y_inc = dy / steps
    x, y = x1, y1
    for i in range(steps + 1):
        print(f"({round_pixel(x)}, {round_pixel(y)})")
        x += x_inc
        y += y_inc

print("DDA Line: (1, 2) to (9, 5)")
dda_line(1, 2, 9, 5)


# 2 Consider a line (2, 1) to (5, 9). Using the simple DDA algorithm, rasterize this line.
def round_pixel(value):
    return int(value + 0.5)

def dda_line(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    steps = max(abs(dx), abs(dy))
    x_inc = dx / steps
    y_inc = dy / steps
    x, y = x1, y1
    for i in range(steps + 1):
        print(f"({round_pixel(x)}, {round_pixel(y)})")
        x += x_inc
        y += y_inc

print("DDA Line: (2, 1) to (5, 9)")
dda_line(2, 1, 5, 9)


#3 Consider a line (1, 6) to (9, 2). Using the simple DDA algorithm, rasterize this line.
def round_pixel(value):
    return int(value + 0.5)

def dda_line(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    steps = max(abs(dx), abs(dy))
    x_inc = dx / steps
    y_inc = dy / steps
    x, y = x1, y1
    for i in range(steps + 1):
        print(f"({round_pixel(x)}, {round_pixel(y)})")
        x += x_inc
        y += y_inc

print("DDA Line: (1, 6) to (9, 2)")
dda_line(1, 6, 9, 2)


#4 Consider a line (2, 4) to (9, 4). Using the simple DDA algorithm, rasterize this line.
def round_pixel(value):
    return int(value + 0.5)

def dda_line(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    steps = max(abs(dx), abs(dy))
    x_inc = dx / steps
    y_inc = dy / steps
    x, y = x1, y1
    for i in range(steps + 1):
        print(f"({round_pixel(x)}, {round_pixel(y)})")
        x += x_inc
        y += y_inc

print("DDA Line: (2, 4) to (9, 4)")
dda_line(2, 4, 9, 4)

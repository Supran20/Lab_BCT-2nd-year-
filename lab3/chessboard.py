import matplotlib.pyplot as plt

def bresenhams(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    Ix = 1 if x2 > x1 else -1
    Iy = 1 if y2 > y1 else -1

    x = x1
    y = y1
    pts = [(x, y)]

    if dx > dy:
        p = 2 * dy - dx
        for _ in range(dx):
            if p < 0:
                x = x + Ix
                p = p + 2 * dy
            else:
                x = x + Ix
                y = y + Iy
                p = p + 2 * dy - 2 * dx
            pts.append((x, y))
    else:
        p = 2 * dx - dy
        for _ in range(dy):
            if p < 0:
                y = y + Iy
                p = p + 2 * dx
            else:
                x = x + Ix
                y = y + Iy
                p = p + 2 * dx - 2 * dy
            pts.append((x, y))

    return pts

def draw_chessboard(x1, y1, x2, y2):
    for i in range(9):
        
        curr_x = round(x1 + i * (x2 - x1) / 8)
        curr_y = round(y1 + i * (y2 - y1) / 8)

      
        v_pts = bresenhams(curr_x, y1, curr_x, y2)
        plt.plot([p[0] for p in v_pts], [p[1] for p in v_pts], color='black')

     
        h_pts = bresenhams(x1, curr_y, x2, curr_y)
        plt.plot([p[0] for p in h_pts], [p[1] for p in h_pts], color='black')

    plt.gca().set_aspect('equal')
    plt.title(f"8x8 Chessboard from ({x1}, {y1}) to ({x2}, {y2})")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.show()


x1 = int(input("Enter starting x1: "))
y1 = int(input("Enter starting y1: "))
x2 = int(input("Enter ending x2: "))
y2 = int(input("Enter ending y2: "))

draw_chessboard(x1, y1, x2, y2)

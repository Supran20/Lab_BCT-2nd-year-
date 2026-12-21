import matplotlib.pyplot as plt

def bresenham_line(x1, y1, x2, y2):
    dx= abs(x2-x1)
    dy= abs(y2-y1)

    step_x= 1 if x2 > x1 else -1
    step_y= 1 if x2 > x1 else -1

    value= dx-dy
    x,y = x1, y1
    points = []

    while True:
        points.append((x,y))

        if x == x2 and y == y2:
            break

        v2= 2* value

        if v2 > -dy:
            value -= dy
            x += step_x

        if v2 < dx:
            value += dx
            y += step_y

    return points

squares = 8
size = 10
board_max = squares * size 

plt.figure(figsize =(6,6))

for i in range(squares+1):
    coord = i* size

    h_points = bresenham_line(0, coord, board_max, coord)
    hx,hy =zip(*h_points)
    plt.plot(hx, hy, color = 'black')

    v_points = bresenham_line(coord, 0, coord, board_max)
    vx, vy = zip(*v_points)
    plt.plot(vx, vy, color='black')

plt.title("8X8 Chessboard Grid using Bresenham's Algorithm")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.axis('equal')
plt.show()



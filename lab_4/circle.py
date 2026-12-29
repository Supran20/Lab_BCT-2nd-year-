#case 1 for (0,r)

import matplotlib.pyplot as plt

def midpoint_circle(xc, yc, r):
  
    x = 0
    y = r
    p = 5 / 4 - r         
    rows = []             
    octant = []            

    k = 0
    while x < y:           
        octant.append((x, y))

        if p < 0:          
            nx, ny = x + 1, y
            np_ = p + 2 * nx + 1
        else:             
            nx, ny = x + 1, y - 1
            np_ = p + 2 * nx - 2 * ny + 1

        rows.append((k, x, y, p, nx, ny, np_))
        x, y, p = nx, ny, np_
        k += 1

    octant.append((x, y)) 
    rows.append((k, x, y, p, None, None, None))
    return rows, octant


def symmetry_points(x, y):
    
    return [(x, y), (y, x), (-x, y), (-y, x),
            (-x, -y), (-y, -x), (x, -y), (y, -x)]


def print_table(rows):
    print(f"{'k':>3} {'xk':>4} {'yk':>4} {'pk':>8}  {'next (x,y)':>12} {'p(k+1)':>10}")
    print("-" * 50)
    for k, x, y, p, nx, ny, np_ in rows:
        if nx is None:
            print(f"{k:>3} {x:>4} {y:>4} {p:>8.2f}  {'--':>12} {'--':>10}")
        else:
            print(f"{k:>3} {x:>4} {y:>4} {p:>8.2f}  ({nx:>2},{ny:>2})      {np_:>10.2f}")


def plot_circle(octant, xc, yc, r):
  
    pts = set()
    for x, y in octant:
        for sx, sy in symmetry_points(x, y):
            pts.add((sx + xc, sy + yc))

    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]

    plt.figure(figsize=(7, 7))
    plt.scatter(xs, ys, c='crimson', s=45, zorder=3, label='Midpoint circle pixels')

    # reference circle
    import numpy as np
    t = np.linspace(0, 2 * np.pi, 400)
    plt.plot(xc + r * np.cos(t), yc + r * np.sin(t), 'b--', alpha=0.4, label='ideal circle')

    plt.plot(xc, yc, 'ko', label='center')
    plt.title(f"Midpoint Circle: center=({xc},{yc}), r={r}")
    plt.xlabel("x"); plt.ylabel("y")
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.legend()
    plt.gca().set_aspect('equal')
    plt.show()


if __name__ == "__main__":
    xc = int(input("Enter center xc: "))
    yc = int(input("Enter center yc: "))
    r = int(input("Enter radius r: "))

    rows, octant = midpoint_circle(xc, yc, r)
    print_table(rows)
    plot_circle(octant, xc, yc, r)





#case 2 for (-r,0)

import matplotlib.pyplot as plt
import numpy as np

def midpoint_circle(xc, yc, r):
    
    x = 0
    y = r
    p = 5 / 4 - r          

    rows = []              
    octant = []            

    k = 0
    while x < y:          
        octant.append((x, y))

        if p < 0:         
            nx, ny = x + 1, y
            np_ = p + 2 * nx + 1
        else:              
            nx, ny = x + 1, y - 1
            np_ = p + 2 * nx - 2 * ny + 1

        rows.append((k, x, y, p, nx, ny, np_))
        x, y, p = nx, ny, np_
        k += 1

    octant.append((x, y)) 
    rows.append((k, x, y, p, None, None, None))
    return rows, octant


def symmetry_points(x, y):
 
    return [(x, y), (y, x), (-x, y), (-y, x),
            (-x, -y), (-y, -x), (x, -y), (y, -x)]


def print_table(rows):
    print(f"{'k':>3} {'xk':>4} {'yk':>4} {'pk':>8}  {'next (x,y)':>12} {'p(k+1)':>10}")
    print("-" * 50)
    for k, x, y, p, nx, ny, np_ in rows:
        if nx is None:
            print(f"{k:>3} {x:>4} {y:>4} {p:>8.2f}  {'--':>12} {'--':>10}")
        else:
            print(f"{k:>3} {x:>4} {y:>4} {p:>8.2f}  ({nx:>2},{ny:>2})      {np_:>10.2f}")


def plot_circle(octant, xc, yc, r):

    pts = set()
    for x, y in octant:
        for sx, sy in symmetry_points(x, y):
            pts.add((sx + xc, sy + yc))

    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]

    plt.figure(figsize=(7, 7))
    plt.scatter(xs, ys, c='crimson', s=45, zorder=3, label='Midpoint circle pixels')

    t = np.linspace(0, 2 * np.pi, 400)
    plt.plot(xc + r * np.cos(t), yc + r * np.sin(t), 'b--', alpha=0.4, label='ideal circle')

    plt.plot(xc, yc, 'ko', label='center')
    plt.title(f"Midpoint Circle: center=({xc},{yc}), r={r}")
    plt.xlabel("x"); plt.ylabel("y")
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.legend()
    plt.gca().set_aspect('equal')
    plt.show()


if __name__ == "__main__":
    r = int(input("Enter radius r: "))
    xc = int(input("Enter center xc: "))
    yc = int(input("Enter center yc: "))

    rows, octant = midpoint_circle(xc, yc, r)
    print_table(rows)
    plot_circle(octant, xc, yc, r)



#case 3 for (0,-r)

import matplotlib.pyplot as plt
import numpy as np

def midpoint_circle(xc, yc, r):
   
    x = 0
    y = r
    p = 5 / 4 - r         

    rows = []             
    octant = []            

    k = 0
    while x < y:          
        octant.append((x, y))

        if p < 0:         
            nx, ny = x + 1, y
            np_ = p + 2 * nx + 1
        else:             
            nx, ny = x + 1, y - 1
            np_ = p + 2 * nx - 2 * ny + 1

        rows.append((k, x, y, p, nx, ny, np_))
        x, y, p = nx, ny, np_
        k += 1

    octant.append((x, y))  # last point where x >= y
    rows.append((k, x, y, p, None, None, None))
    return rows, octant


def symmetry_points(x, y):
   
    return [(x, y), (y, x), (-x, y), (-y, x),
            (-x, -y), (-y, -x), (x, -y), (y, -x)]


def print_table(rows):
    print(f"{'k':>3} {'xk':>4} {'yk':>4} {'pk':>8}  {'next (x,y)':>12} {'p(k+1)':>10}")
    print("-" * 50)
    for k, x, y, p, nx, ny, np_ in rows:
        if nx is None:
            print(f"{k:>3} {x:>4} {y:>4} {p:>8.2f}  {'--':>12} {'--':>10}")
        else:
            print(f"{k:>3} {x:>4} {y:>4} {p:>8.2f}  ({nx:>2},{ny:>2})      {np_:>10.2f}")


def plot_circle(octant, xc, yc, r):
  
    pts = set()
    for x, y in octant:
        for sx, sy in symmetry_points(x, y):
            pts.add((sx + xc, sy + yc))

    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]

    plt.figure(figsize=(7, 7))
    plt.scatter(xs, ys, c='crimson', s=45, zorder=3, label='Midpoint circle pixels')

    t = np.linspace(0, 2 * np.pi, 400)
    plt.plot(xc + r * np.cos(t), yc + r * np.sin(t), 'b--', alpha=0.4, label='ideal circle')

    plt.plot(xc, yc, 'ko', label='center')
    plt.title(f"Midpoint Circle: center=({xc},{yc}), r={r}")
    plt.xlabel("x"); plt.ylabel("y")
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.legend()
    plt.gca().set_aspect('equal')
    plt.show()


if __name__ == "__main__":
    r = int(input("Enter radius r: "))
    xc = int(input("Enter center xc: "))
    yc = int(input("Enter center yc: "))

    rows, octant = midpoint_circle(xc, yc, r)
    print_table(rows)
    plot_circle(octant, xc, yc, r)


import matplotlib.pyplot as plt
 
def midpoint_circle(r):
    x, y = 0, r
    p = 1 - r                     
    steps = [(0, p, (x, y))]
    while x < y:
        x += 1
        if p < 0:                 
            p = p + 2 * x + 1
        else:                     
            y -= 1
            p = p + 2 * x - 2 * y + 1
        steps.append((len(steps), p, (x, y)))
    return steps
 
def symmetric_points(xc, yc, x, y):
    pts = [(x, y), (y, x), (-x, y), (-y, x),
           (x, -y), (y, -x), (-x, -y), (-y, -x)]
    return {(xc + a, yc + b) for a, b in pts}
 
 
xc = int(input("Enter xc: "))
yc = int(input("Enter yc: "))
r = int(input("Enter radius r: "))
 
steps = midpoint_circle(r)
 
print("Step    p    (x, y)")
for k, p, (x, y) in steps:
    print(f"{k:<7} {p:<4} ({x}, {y})")
 
pixels = set()
for _, _, (x, y) in steps:
    pixels |= symmetric_points(xc, yc, x, y)
print("Total pixels plotted:", len(pixels))
 
xs = [px for px, py in pixels]
ys = [py for px, py in pixels]
plt.figure(figsize=(5, 5))
plt.scatter(xs, ys, color="tab:blue")
plt.scatter([xc], [yc], color="red", marker="x", label="centre")
plt.title("Mid-Point Circle Algorithm")
plt.xlabel("X")
plt.ylabel("Y")
plt.grid(True)
plt.axis("equal")
plt.legend()
plt.show()
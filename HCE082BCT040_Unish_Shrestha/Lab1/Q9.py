# Write slope(p1,p2) that returns dy/dx or none for a vertical line
def slope(p1, p2):
    x1, y1 = p1
    x2, y2 = p2

    dx = x2 - x1
    dy = y2 - y1

    if dx == 0:
        return None

    return dy / dx


print(slope((2, 2), (3, 6)))  # Gives Output
print(slope((4, 2), (4, 8)))  # Vertical line

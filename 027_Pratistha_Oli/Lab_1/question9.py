def slope(p1,p2):
    x1 , y1 = p1
    x2 , y2 = p2

    dx = x2-x1
    dy = y2-y1

    if dx == 0:
        return None
    else:
        return dy/dx

point1 = (2,3)
point2 = (4,7)

print("Slope=",slope(point1,point2))

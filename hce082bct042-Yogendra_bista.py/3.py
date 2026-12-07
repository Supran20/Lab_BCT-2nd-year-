
x1 = float(input("Enter x coordinates = "))
y1 = float(input("enter y coordinates = "))

if x1>0 and y1>0:
    print(f"first quadrant:({x1}, {y1})")
elif x1<0 and y1>0:
    print(f"second quadrant:({x1},{y1})")
elif x1<0 and y1<0:
    print(f"third quadrant:({x1},{y1})")
elif x1>0 and y1<0:
    print(f"fourth quadrant:({x1},{y1})")
elif x1==0 and y1==0:
    print(f"origin:({x1},{y1})")
elif x1==0:
    print(f"y-axis:({x1},{y1})")
else:
    print(f"x-axis:({x1},{y1})")
    

print(f"Point 1: ({x1}, {y1})")
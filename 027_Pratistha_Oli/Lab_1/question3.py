x = float(input("Enter x:"))
y = float(input("Enter y:"))

if x==0 or y==0:
    print("Point is on axis")
elif x>0 and y>0:
    print("First Quadrant")
elif x<0 and y>0:
    print("Second Quadrant")
elif x<0 and y<0:
    print("Third Quadrant")
else:
    print("Fourth Quadrant")


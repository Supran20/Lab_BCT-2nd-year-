x=int(input("Enter the x co-ordinate:"))
y=int(input("Enter the y co-ordinate:"))

print(f"co-ordinate=({x},{y})")

if x>0 and y>0:
    print("First Quadrant")

elif x<0 and y<0:
    print("Third quadrant")

elif x<0 and y>0:
    print("Second Quadrant")

else:
    print("Fourth Quadrant")


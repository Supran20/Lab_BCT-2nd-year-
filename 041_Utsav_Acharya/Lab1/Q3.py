x = int(input("Enter the value of x:"))
y = int(input("Enter the value of y:"))

if x > 0 and y > 0:
    print("The point is in the first quadrant")
elif x < 0 and y > 0:
    print("The point is in the second quadrant")
elif x < 0 and y < 0:
    print("The point is in the third quadrant")
else:
    print("The point is in the fourth quadrant")
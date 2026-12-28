# Ask the user for x and y and print which quadrant the point is in
print("Enter the value of x and y")
x = int(input())
y = int(input())
if x > 0 and y > 0:
    print("The point is in the first quadrant")
elif x < 0 and y > 0:
    print("The point is in the second quadrant")
elif x < 0 and y < 0:
    print("The point is in the third quadrant")
else:
    print("The point is in the fourth quadrant")

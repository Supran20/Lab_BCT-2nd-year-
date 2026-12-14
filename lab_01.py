# task 1 
x1=int(input("Enter first number:"))
x2=int(input("Enter second  number:"))

y1=int(input("enter third number:"))
y2=int(input("enter fourth number:"))

dx=x2-x1 
dy=y2-y1 
print(f"dx={dx}")
print(f"dy={dy}")

# Task 2 
num=int(input("enter a number:"))

if num>0:
    print("Positive")
elif num<0:
    print("Negative")
else:
    print("zero")

#Task 3 
num=int(input("enter a number:"))
x=num
i=1
for i in range(1,11):
    x=num*i
    print(f"{num}*{i}={x}")

#Task 4
num1=int(input("enter a number:"))

sum=(num1(num1+1))/2
print(f"The sum is:{sum}")


#Task 5
details = {"name":"ram","Roll":34,"marks":87}
print(details.items())

#Task 6 
multiples = [ 3 * i in range(1,11)]
print(multiples)

#Task 7 
n=int(input("enter a number:"))

def is_even(n):
    if n%2==0: 
        return True
    else: 
        return False 

#Task 8
def slope(p1, p2):    
  dx = p2[0] - p1[0]    
  dy = p2[1] - p1[1]    
  if dx == 0:        
    return None    
  return dy / dx 

  print(slope((3, 4), (5, 6))) 
  print(slope((2, 1), (9, 5))) 

  #Task 9
  x = float(input("Enter x: ")) 
y = float(input("Enter y: ")) 
if x == 0 and y == 0:
    print("Origin") 
elif x == 0:    
  print("On the y-axis") 
elif y == 0:    
  print("On the x-axis")
elif x > 0 and y > 0:    
  print("First quadrant") 
elif x < 0 and y > 0:    
  print("Second quadrant") 
elif x < 0 and y < 0:    
  print("Third quadrant")
else:    
  print("Fourth quadrant") 



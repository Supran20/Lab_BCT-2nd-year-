print("Program for sum upto n th term")
n=int(input("Enter the term n: "))
sum=0
for i in range(1,n+1):
    sum=sum+i
print("The sum of first n natural numbers is: ",sum)

print("Slope")
def slope(p1, p2):
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    if dx == 0:
        return none  
        return dy / dx

print(slope((1, 2), (3, 4)))    
print(slope((1, 2), (1, 2)))  

print("Quadrant")
x=int(input("Enter a number : "))
y=int(input("Enter another number : "))

if x>0 and y>0:
    print("It lies in first quadrant")
elif x<0 and y>0:
    print("It lies in second quadrant")
elif x<0 and y<0:
    print("It lies in third quadrant")
elif x>0 and y<0:
    print("It lies in fourth quadrant")
elif x==0 and y!=0:
    print("It lies on y-axis")
elif x!=0 and y==0:
    print("It lies on x-axis")
else:
    print("It lies at the origin")

print("Eligible or not")
age=int(input("Enter your age:" ))
if age>18:
	print("You are eligible")
else:
	print("You are not eligible")

print("Difference in x and y")
x1=int(input("Enter the first number: "))
y1=int(input("Enter the second number: "))
x2=int(input("Enter the third number: "))
y2=int(input("Enter the fourth number: "))
dx=x2-x1
dy=y2-y1
print("The difference in x is: ", dx)
print("The difference in y is: ", dy)

print("Multiplication")
x=int(input("Enter a number for multipication table: "))
for i in range(1,11):
    print(x,"*",i,"=",x*i)

print("list comprehension")
multiples=[3*i for i in range(1,11)]
print("The multiples of 3 are: ",multiples)
multiples1= [5*i for i in range(1,21)]
print("The multiples of 5 are:",multiples1)

print("even")
number=int(input("Enter a number: "))
def is_even(number):
    if number%2==0:
        print("True")
    else:
        print("False")
is_even(number)

print("dictionary")
student={
	"name":"John",
	"age":20,
	"courses":["Math","CompSci"]
}
for key, value in student.items():
	print(key,":",value)

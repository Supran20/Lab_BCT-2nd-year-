# multiplication table of a number
print("Enter a number")
num = int(input())
print("The multiplication table of", num, "is:")
for i in range(1, 11):
    mul = num * i
    print(mul)

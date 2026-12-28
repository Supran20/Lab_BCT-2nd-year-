num=int(input("enter any number = "))

print("The multiplication table of", num, "is:")
for i in range(1, 11):
    mul = num * i
    print(mul)
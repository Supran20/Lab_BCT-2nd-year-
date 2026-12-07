number=int(input("Enter any number:"))

if number==0 or number<0:
    print("Enter a valid integer!")

for i in range(1,11):
    print(f"{number}X{i}={number*i}")
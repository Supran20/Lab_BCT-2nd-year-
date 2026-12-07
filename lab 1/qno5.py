number=int(input("Enter any number:"))
total=0

for i in range(1,number+1):
    total = total + i

print(f"Sum from 1 to {number}:{total}")
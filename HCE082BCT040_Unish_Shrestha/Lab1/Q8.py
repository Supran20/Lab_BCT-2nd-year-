# write is_even(n) function that returns True or False
print("Enter a number")
n = int(input())


def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False


print(is_even(n))

# 15. Write a function to check whether a number is even or odd.

def check_even_odd(n):
    if n % 2 == 0:
        return "Even"
    return "Odd"

num = int(input("Enter an integer: "))
print(num, "is", check_even_odd(num))

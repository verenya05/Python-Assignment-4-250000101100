# 17. Write a function to calculate the factorial of a number.

def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

num = int(input("Enter a non-negative integer: "))
if num >= 0:
    print("Factorial:", factorial(num))
else:
    print("Invalid input.")

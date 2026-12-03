# 43. Write a program to import the math module and calculate the square root and factorial of a number.

import math

num = int(input("Enter a non-negative integer: "))
if num >= 0:
    print("Square root:", math.sqrt(num))
    print("Factorial:", math.factorial(num))
else:
    print("Please enter a non-negative integer.")

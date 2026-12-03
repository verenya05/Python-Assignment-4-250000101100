# 6. Write a program to calculate the square root of a number using the math module.

import math

num = float(input("Enter a non-negative number: "))
if num >= 0:
    print("Square root:", math.sqrt(num))
else:
    print("Cannot compute square root of a negative number.")

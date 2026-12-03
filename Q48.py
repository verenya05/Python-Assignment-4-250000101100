# 48. Write a program to use the math module to calculate the value of a mathematical expression.

import math

x = float(input("Enter value of x: "))
result = math.sqrt(x ** 2 + 25) + math.pow(x, 3) - math.cos(0)
print("Result of sqrt(x^2 + 25) + x^3 - cos(0):", round(result, 4))

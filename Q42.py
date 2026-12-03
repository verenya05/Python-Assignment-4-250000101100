# 42. Write a program to create a module containing functions for addition, subtraction, multiplication and division.

import importlib
import os
import sys

module_code = """def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    return "Cannot divide by zero"
"""

with open("calc_module.py", "w", encoding="utf-8") as f:
    f.write(module_code)

if os.getcwd() not in sys.path:
    sys.path.insert(0, os.getcwd())
importlib.invalidate_caches()
import calc_module

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
print("Addition:", calc_module.add(a, b))
print("Subtraction:", calc_module.subtract(a, b))
print("Multiplication:", calc_module.multiply(a, b))
print("Division:", calc_module.divide(a, b))

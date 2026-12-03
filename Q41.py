# 41. Write a Python program to create a user-defined module containing a function to calculate the square of a number and import it into another program.

import importlib
import os
import sys

with open("square_module.py", "w", encoding="utf-8") as f:
    f.write("def square(n):\n    return n * n\n")

if os.getcwd() not in sys.path:
    sys.path.insert(0, os.getcwd())
importlib.invalidate_caches()
import square_module

num = float(input("Enter a number: "))
print("Square:", square_module.square(num))

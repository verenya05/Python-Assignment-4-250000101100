# 50. Write a program to create a simple user-defined package containing two modules and import functions from both modules.

import importlib
import os
import sys

os.makedirs("my_package", exist_ok=True)
with open("my_package/__init__.py", "w", encoding="utf-8") as f:
    f.write("")

with open("my_package/math_ops.py", "w", encoding="utf-8") as f:
    f.write("def add(a, b):\n    return a + b\n")

with open("my_package/string_ops.py", "w", encoding="utf-8") as f:
    f.write("def to_upper(text):\n    return text.upper()\n")

if os.getcwd() not in sys.path:
    sys.path.insert(0, os.getcwd())
importlib.invalidate_caches()
from my_package.math_ops import add
from my_package.string_ops import to_upper

print("Addition using package module:", add(15, 25))
print("Uppercase using package module:", to_upper("hello python"))

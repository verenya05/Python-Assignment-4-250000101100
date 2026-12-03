# 49. Write a program to create a user-defined module for student marks calculation and use it in another Python program.

import importlib
import os
import sys

marks_code = """def total_marks(marks):
    return sum(marks)

def percentage(marks):
    return sum(marks) / len(marks)

def grade(pct):
    if pct >= 90:
        return "A+"
    elif pct >= 75:
        return "A"
    elif pct >= 60:
        return "B"
    elif pct >= 50:
        return "C"
    return "F"
"""

with open("marks_module.py", "w", encoding="utf-8") as f:
    f.write(marks_code)

if os.getcwd() not in sys.path:
    sys.path.insert(0, os.getcwd())
importlib.invalidate_caches()
import marks_module

marks = [85, 90, 78, 92, 88]
tot = marks_module.total_marks(marks)
pct = marks_module.percentage(marks)
grd = marks_module.grade(pct)

print("Marks:", marks)
print("Total:", tot)
print("Percentage:", pct)
print("Grade:", grd)

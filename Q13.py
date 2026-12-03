# 13. Write a function to calculate the area of a circle.

import math

def area_of_circle(radius):
    return math.pi * radius * radius

r = float(input("Enter radius of the circle: "))
print("Area of circle:", round(area_of_circle(r), 2))

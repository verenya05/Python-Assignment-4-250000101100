# 9. Write a program to calculate the value of sine, cosine and tangent for a given angle.

import math

angle_deg = float(input("Enter angle in degrees: "))
angle_rad = math.radians(angle_deg)

print(f"sin({angle_deg}):", round(math.sin(angle_rad), 4))
print(f"cos({angle_deg}):", round(math.cos(angle_rad), 4))
print(f"tan({angle_deg}):", round(math.tan(angle_rad), 4))

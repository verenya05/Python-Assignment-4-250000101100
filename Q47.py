# 47. Write a program to use the random module to generate five random integers.

import random

print("Five random integers between 1 and 100:")
for _ in range(5):
    print(random.randint(1, 100), end=" ")
print()

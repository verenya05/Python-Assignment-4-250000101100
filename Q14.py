# 14. Write a function to find the square and cube of a given number.

def square_and_cube(n):
    return n ** 2, n ** 3

num = float(input("Enter a number: "))
sq, cb = square_and_cube(num)
print("Square:", sq)
print("Cube:", cb)

# 16. Write a function to find the greatest among three numbers.

def greatest_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    return c

x = float(input("Enter first number: "))
y = float(input("Enter second number: "))
z = float(input("Enter third number: "))
print("Greatest number:", greatest_of_three(x, y, z))

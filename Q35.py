# 35. Write a function that returns both the sum and product of two numbers.

def sum_and_product(a, b):
    return a + b, a * b

x = float(input("Enter first number: "))
y = float(input("Enter second number: "))
s, p = sum_and_product(x, y)
print("Sum:", s)
print("Product:", p)

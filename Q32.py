# 32. Write a function to demonstrate variable-length arguments using *args.

def total_sum(*args):
    return sum(args)

print("Sum of 2 numbers:", total_sum(10, 20))
print("Sum of 5 numbers:", total_sum(1, 2, 3, 4, 5))

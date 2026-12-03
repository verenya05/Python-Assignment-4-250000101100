# 4. Write a program to demonstrate type conversion using int(), float() and str().

num_str = "42"
num_int = int(num_str)
num_float = float(num_int)
back_to_str = str(num_float)

print("Original string:", repr(num_str), type(num_str))
print("Converted to int:", num_int, type(num_int))
print("Converted to float:", num_float, type(num_float))
print("Converted to str:", repr(back_to_str), type(back_to_str))

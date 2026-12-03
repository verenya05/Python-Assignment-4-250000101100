# 38. Write a program to demonstrate the difference between local and global variables having the same name.

value = 100

def test_scope():
    value = 50
    print("Inside function (local value):", value)

test_scope()
print("Outside function (global value):", value)

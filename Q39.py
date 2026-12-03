# 39. Write a program to modify a global variable inside a function using the global keyword.

counter = 0

def increment():
    global counter
    counter += 1

print("Before increment:", counter)
increment()
increment()
print("After two increments:", counter)

# 37. Write a program to demonstrate the use of global variables inside a function.

course = "B.Tech CSE"

def show_global():
    print("Inside function, course:", course)

show_global()
print("Outside function, course:", course)

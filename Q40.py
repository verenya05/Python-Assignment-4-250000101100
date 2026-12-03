# 40. Write a program to demonstrate how local variables behave when two different functions use variables with the same name.

def func_one():
    x = 10
    print("Inside func_one, x =", x)

def func_two():
    x = 20
    print("Inside func_two, x =", x)

func_one()
func_two()
func_one()

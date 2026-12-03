# 34. Write a function that accepts a string and returns the number of uppercase and lowercase characters.

def count_case(text):
    upper = sum(1 for ch in text if ch.isupper())
    lower = sum(1 for ch in text if ch.islower())
    return upper, lower

s = input("Enter a string: ")
u, l = count_case(s)
print("Uppercase characters:", u)
print("Lowercase characters:", l)

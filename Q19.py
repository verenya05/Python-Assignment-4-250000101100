# 19. Write a function to check whether a string is a palindrome.

def is_palindrome(text):
    cleaned = text.lower()
    return cleaned == cleaned[::-1]

s = input("Enter a string: ")
if is_palindrome(s):
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")

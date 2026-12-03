# 24. Write a function to count vowels in a given string.

def count_vowels(text):
    count = 0
    for ch in text.lower():
        if ch in "aeiou":
            count += 1
    return count

s = input("Enter a string: ")
print("Number of vowels:", count_vowels(s))

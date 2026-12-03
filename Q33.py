# 33. Write a function that accepts a list as an argument and returns its largest element.

def get_largest(lst):
    return max(lst)

data = [15, 42, 8, 99, 27]
print("List:", data)
print("Largest element:", get_largest(data))

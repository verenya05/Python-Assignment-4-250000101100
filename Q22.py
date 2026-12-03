# 22. Write a function to find the largest element in a list.

def find_largest(items):
    largest = items[0]
    for item in items[1:]:
        if item > largest:
            largest = item
    return largest

numbers = [12, 67, 34, 89, 23]
print("List:", numbers)
print("Largest element:", find_largest(numbers))

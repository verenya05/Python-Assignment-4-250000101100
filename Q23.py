# 23. Write a function to calculate the average of a list of numbers.

def calculate_average(numbers):
    return sum(numbers) / len(numbers)

nums = [10, 20, 30, 40, 50]
print("List:", nums)
print("Average:", calculate_average(nums))

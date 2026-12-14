# Day 6 - Python Lists
# Program 7: Sorting and Reversing Lists

numbers = [45, 12, 89, 23, 67, 10]

# Original List
print("Original List:", numbers)

# Sorting in Ascending Order
numbers.sort()
print("Ascending Order:", numbers)

# Sorting in Descending Order
numbers.sort(reverse=True)
print("Descending Order:", numbers)

# Reversing the List
numbers.reverse()
print("Reversed List:", numbers)

# Using sorted() without changing original list
marks = [85, 45, 95, 60, 75]
sorted_marks = sorted(marks)

print("Original Marks:", marks)
print("Sorted Marks:", sorted_marks)

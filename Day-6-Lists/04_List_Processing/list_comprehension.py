 # Day 6 - Python Lists
# Program 11: List Comprehension

# Creating Original List
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print("Original List:", numbers)

# Finding Squares
squares = [number ** 2 for number in numbers]
print("Squares:", squares)

# Finding Even Numbers
even_numbers = [number for number in numbers if number % 2 == 0]
print("Even Numbers:", even_numbers)

# Finding Odd Numbers
odd_numbers = [number for number in numbers if number % 2 != 0]
print("Odd Numbers:", odd_numbers)

# Finding Numbers Greater Than 5
greater_numbers = [number for number in numbers if number > 5]
print("Numbers Greater Than 5:", greater_numbers)

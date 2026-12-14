"""Day 6 - Python Lists: filtering elements."""

numbers = [10, 15, 20, 25, 30, 35, 40, 45, 50]

print("Original List:", numbers)

# Filter even numbers
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print("Even Numbers:", even_numbers)

# Filter odd numbers
odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))
print("Odd Numbers:", odd_numbers)

# Numbers greater than 25
greater_numbers = list(filter(lambda x: x > 25, numbers))
print("Numbers Greater Than 25:", greater_numbers)

# Numbers less than 30
smaller_numbers = list(filter(lambda x: x < 30, numbers))
print("Numbers Less Than 30:", smaller_numbers)

"""Demonstrate the list count() and index() methods."""

fruits = ["Apple", "Banana", "Mango", "Apple", "Orange", "Apple"]

# Display the original list.
print("Original List:", fruits)

# Count occurrences of selected fruits.
apple_count = fruits.count("Apple")
print("Apple Count:", apple_count)

banana_count = fruits.count("Banana")
print("Banana Count:", banana_count)

# Find the index of the first occurrence of selected fruits.
apple_index = fruits.index("Apple")
print("Apple Index:", apple_index)

mango_index = fruits.index("Mango")
print("Mango Index:", mango_index)

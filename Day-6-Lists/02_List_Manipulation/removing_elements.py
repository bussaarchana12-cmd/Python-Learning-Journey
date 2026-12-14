"""Day 6 - Python Lists: Removing Elements."""

fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"]

print("Original List:", fruits)

# Remove an element by value.
fruits.remove("Banana")
print("After Remove:", fruits)

# Remove an element using its index.
fruits.pop(1)
print("After Pop:", fruits)

# Delete the last element.
del fruits[-1]
print("Final List:", fruits)

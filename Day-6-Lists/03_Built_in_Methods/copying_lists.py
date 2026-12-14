 # Day 6 - Python Lists
# Program 9: Copying Lists

# Creating Original List
original_list = ["Python", "Java", "C++"]

print("Original List:", original_list)

# Copying the List
copied_list = original_list.copy()

print("Copied List:", copied_list)

# Updating Copied List
copied_list.append("JavaScript")

# Displaying Both Lists
print("Original List After Copy:", original_list)
print("Copied List After Update:", copied_list)

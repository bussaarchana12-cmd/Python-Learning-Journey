"""A simple shopping cart using a Python list."""

cart = ["Apple", "Milk", "Bread"]

print("Shopping Cart:", cart)

# Adding items
cart.append("Eggs")
cart.append("Rice")

print("After Adding Items:", cart)

# Removing an item
cart.remove("Milk")

print("After Removing Item:", cart)

# Total items
print("Total Items:", len(cart))

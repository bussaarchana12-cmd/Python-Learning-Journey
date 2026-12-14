 # Day 6 - Python Lists
# Program 10: Iteration with Enumerate

# Creating a list of students
students = ["Archana", "Sai", "Hasini", "Siri", "Rahul"]

# Iterating through the list
print("Student Names:")

for student in students:
	print(student)

# Using enumerate()
print("\nStudent Names with Index:")

for index, student in enumerate(students):
	print(index, student)

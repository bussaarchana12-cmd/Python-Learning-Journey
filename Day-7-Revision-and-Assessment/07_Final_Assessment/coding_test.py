print("===== PYTHON FINAL ASSESSMENT =====")

# Question 1: Student Details
name = input("Enter your name: ")
age = int(input("Enter your age: "))

# Question 2: Marks and Average
mark1 = float(input("Enter marks in Subject 1: "))
mark2 = float(input("Enter marks in Subject 2: "))
mark3 = float(input("Enter marks in Subject 3: "))

total = mark1 + mark2 + mark3
average = total / 3

# Question 3: Grade Calculation
if mark1 < 0 or mark2 < 0 or mark3 < 0 or mark1 > 100 or mark2 > 100 or mark3 > 100:
	print("Invalid marks entered")
else:
	print("\n===== STUDENT REPORT =====")
	print("Name:", name)
	print("Age:", age)
	print("Total Marks:", total)
	print("Average:", round(average, 2))

	if mark1 >= 40 and mark2 >= 40 and mark3 >= 40:
		print("Result: PASS")

		if average >= 90:
			print("Grade: A")
		elif average >= 80:
			print("Grade: B")
		elif average >= 70:
			print("Grade: C")
		else:
			print("Grade: D")
	else:
		print("Result: FAIL")

# Question 4: Multiplication Table
number = int(input("\nEnter a number for multiplication table: "))

print("\n===== MULTIPLICATION TABLE =====")

for i in range(1, 11):
	print(number, "x", i, "=", number * i)

print("\n===== ASSESSMENT COMPLETED =====")

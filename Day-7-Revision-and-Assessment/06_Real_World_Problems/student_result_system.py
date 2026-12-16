 # Student Result Management System

student_name = input("Enter student name: ")

marks1 = float(input("Enter marks in Subject 1: "))
marks2 = float(input("Enter marks in Subject 2: "))
marks3 = float(input("Enter marks in Subject 3: "))

total = marks1 + marks2 + marks3
average = total / 3

print("\n========== STUDENT RESULT ==========")
print("Student Name:", student_name)
print("Total Marks:", total)
print("Average Marks:", average)

if marks1 >= 40 and marks2 >= 40 and marks3 >= 40:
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

print("====================================")

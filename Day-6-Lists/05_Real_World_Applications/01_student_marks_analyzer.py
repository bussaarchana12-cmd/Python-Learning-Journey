 # Student Marks Analyzer

marks = [85, 90, 78, 92, 88]

print("Student Marks:", marks)

total = sum(marks)
average = total / len(marks)

print("Total Marks:", total)
print("Average Marks:", average)
print("Highest Marks:", max(marks))
print("Lowest Marks:", min(marks))

marks.append(95)

print("Updated Marks:", marks)

 # Day 5 - Functions Practice Questions

# 1. Square of a Number

def square(number):
	return number * number

print("Square:", square(5))


# 2. Even or Odd

def check_number(number):
	if number % 2 == 0:
		print("Even Number")
	else:
		print("Odd Number")

check_number(10)
check_number(7)


# 3. Find Maximum Number

def find_max(a, b):
	if a > b:
		return a
	else:
		return b

print("Maximum:", find_max(25, 40))


# 4. Addition of Two Numbers

def add(a, b):
	return a + b

print("Addition:", add(10, 20))


# 5. Factorial of a Number

def factorial(number):
	result = 1
	for i in range(1, number + 1):
		result = result * i
	return result

print("Factorial:", factorial(5))


# 6. Reverse a String

def reverse_string(text):
	return text[::-1]

print("Reverse:", reverse_string("Python"))


# 7. Check Positive or Negative

def check_positive(number):
	if number > 0:
		print("Positive Number")
	elif number < 0:
		print("Negative Number")
	else:
		print("Zero")

check_positive(10)
check_positive(-5)
check_positive(0)

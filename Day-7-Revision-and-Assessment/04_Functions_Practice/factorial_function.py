def calculate_factorial(number):
	factorial = 1

	for i in range(1, number + 1):
		factorial = factorial * i

	return factorial


num = int(input("Enter a number: "))

result = calculate_factorial(num)

print("Factorial:", result)

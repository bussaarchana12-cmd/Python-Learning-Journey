 # Day 5 - Multiple Arguments

def add_numbers(*args):
	total = 0

	for number in args:
		total = total + number

	print("Total:", total)


add_numbers(10, 20)
add_numbers(10, 20, 30)
add_numbers(10, 20, 30, 40)

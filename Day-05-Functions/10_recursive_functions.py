 # Day 5 - Recursive Functions

def countdown(number):
	if number == 0:
		print("Finished!")
	else:
		print(number)
		countdown(number - 1)


countdown(5)

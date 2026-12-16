number = int(input("Enter a number: "))

original_number = number
total = 0
digits = len(str(number))

while number > 0:
    digit = number % 10
    total = total + digit ** digits
    number = number // 10

if total == original_number:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")

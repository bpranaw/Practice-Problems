# This Program finds the sum of the odd perfect squares up to x
# Square: n*n
#   square_sum = 0
#   For n = 0 -> n = (x = 906) and odd:
#       square = n*n
#       square_sum += square

x = int(input("Give me a positive integer to find the sum of all the perfect odd square x*x.\n"))
square_sum = 0
for n in range(x + 1):
	if n % 2:
		square = n * n
		square_sum += square

print(square_sum)

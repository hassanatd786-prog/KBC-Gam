# We use input() to get data from the user
num1 = input("Enter the first number: ")
num2 = input("Enter the second number: ")

# We must convert the inputs (which are strings) to integers or floats
# We use float() instead of int() so we can handle decimals (like 5.5)
n1 = float(num1)
n2 = float(num2)

# Now we perform the calculations
add = n1 + n2
sub = n1 - n2
mul = n1 * n2
div = n1 / n2

# And we print the results
print("Addition: ", add)
print("Subtraction: ", sub)
print("Multiplication: ", mul)
print("Division: ", div)

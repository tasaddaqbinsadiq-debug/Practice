# Get the two numbers.
num_1 = int(input('Enter the first number: '))
num_2 = int(input('Enter the second number: '))

# Perform the arithmetic Operations
Sum = num_1 + num_2
Diff = num_1 - num_2
Prod = num_1 * num_2
if num_2 == 0:
    Div = 'Cannot divide by zero.'
else:
    Div = num_1 / num_2


# Get Squares
sq_1 = num_1**2
sq_2 = num_2**2

# Print the output(calculated values)
print('Sum: ', Sum)
print('Diff: ', Diff)
print('Prod: ', Prod)
print('Div: ', Div)
print('Square of First Number: ', sq_1)
print('Square of Second Number: ', sq_2)

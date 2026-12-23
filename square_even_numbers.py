# Initialize list for adding values
values = []

# Instruct user put fullstop(.) for stop asking for input
print('Enter Values and to END enter fullstop(.)')

# Get input and append it in the list(values)
while(True):
    a = input('Enter a number: ')
    if a != '.':
        values.append(int(a))
    else:
        break

# Checks for even numbers and squares them
for i in range(len(values)):
    if values[i] % 2 == 0:
        values[i] = values[i]**2


# Prints list
print(values)

# Get the string from the user
sen = input('Enter the string: ')

# Initialize empty list for addition
letters = []

# Check for repetition and print accordingly
for i in sen:
    flag = False
    for j in letters:
        if j == i:
            flag = True
            break

    if not flag:
        letters.append(i)

# Print list
print(letters)

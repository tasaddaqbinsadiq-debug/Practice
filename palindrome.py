# Run loop to get string infinitely
while True:

    # Gets String from the user
    string = input('Enter a string (No or Quit to stop): ')

    # Checks if user gives "No" or "Quit" (break if yes)
    if string == 'No' or string == 'Quit':
        break

    # Gets reverse of the string
    reverse = ''

    for _ in range(len(string)-1,-1,-1):
        reverse = reverse + string[_]

    # Checks for palindrome and prints accordingly
    if reverse == string:
        print("It is a palindrome")
    else:
        print('It is not a palindrome')

# Get the 3 sides from the user
a = int(input('Enter side a: '))
b = int(input('Enter side b: '))
c = int(input('Enter side c: '))

# Check If numbers are zero:
if (a > 0) and (b > 0) and (c > 0):

# Check Conditions for triangle and print accordingly
    if (a+b > c) and (a+c > b) and (b+c > a):
        print('It is a triangle.')
    else:
        print('It is not a triangle.')
else:
    print('Invalid Input')

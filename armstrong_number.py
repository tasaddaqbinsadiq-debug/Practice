# Get number from the user
num = int(input('Enter the number: '))

# Initialize variables for count
count1 = num
count2 = num

# Initialize variables for Equation
power = 1
Arm = 0

# Get Power
while count1 >= 10:
    power += 1
    count1 = count1 // 10

# Equate Armstrong number
while count2 > 0:
    digit = count2 % 10
    Arm = Arm + (digit ** power)
    count2 = count2 // 10

# Print Output
if num < 0:
    print("Enter a non-negative integer.")
elif Arm == num:
    print("It is an Armstrong number.")
else:
    print("It is not an Armstrong number.")

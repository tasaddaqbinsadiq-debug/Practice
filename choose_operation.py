# Get the two numbers
a = int(input('Enter First number:'))
b = int(input('Enter Second number:'))

# Get the operation number
op_no = int(input('Enter Operation Number(Addition(0),Subtraction(1),Multiplication(2),Division(3)):'))

#Check operation number and give output accordingly
if op_no == 0:
    print('Addition is:',a+b)
elif op_no == 1:
    print('Subtraction is:',a-b)
elif op_no == 2:
    print('Multiplication is:',a*b)
elif op_no == 3:
    if b == 0:
        print('Cannot divide by zero.')
    else:
        print('Division is:', a / b)
else:
    print('Invalid Operation')

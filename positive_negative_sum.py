# Initialize Positive/Negative count and sum

p_count = 0
n_count = 0
p_sum = 0
n_sum = 0

#Get input and equate
while(True):
    num = int(input('Enter a number (0 to stop): '))

    if (num > 0):
        p_count += 1
        p_sum = p_sum + num

    elif (num < 0):
        n_count += 1
        n_sum = n_sum + num

    else:
        break


#Print Sum and count of numbers
print('Positive numbers: ', p_count)
print('Negative numbers: ', n_count)
print('Positive sum: ', p_sum)
print('Negative sum:', n_sum)

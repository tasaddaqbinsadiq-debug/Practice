# Sum the first n multiples of n.
n = int(input('Enter a number: '))

# Initialize sum and start loop
i = 1
Sum = 0


while(i <= n):

    sub_sum = 0
    j = 1

    # Add n exactly i times.
    while(j <= i):
        sub_sum += n
        j += 1

    print(sub_sum)

    # Add this multiple to the total.
    Sum += sub_sum
    i += 1

# Print Main Sum
print(Sum)

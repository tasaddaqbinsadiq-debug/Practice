# Get n and k from the user
n = int(input('Enter the starting number: '))
k = int(input('Enter the ending number: '))

if n > k:
    print("The start must not exceed the end.")
    raise SystemExit

# Track the total, product and number of values.
Sum = 0
Prod = 1
Deno = 0

# Perform operations via while loop
while (n <= k):
    Sum = Sum + n
    Prod = Prod * n
    Deno += 1
    n += 1

# Calculate Average
average = Sum / Deno

# Print Output
print('Sum: ', Sum)
print('Product: ', Prod)
print('Average: ', average)

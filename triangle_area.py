# Get the 3 sides of the triangle from the user
a = int(input('Enter side a: '))
b = int(input('Enter side b: '))
c = int(input('Enter side c: '))

if a + b <= c or b + c <= a or a + c <= b:
    print("These sides cannot form a triangle.")
    raise SystemExit

# Calculate the semiperimeter.
s = (a + b + c) / 2

# Calculate 'Area'
area = (s*(s-a)*(s-b)*(s-c))**(1/2)

# Print the output(Area)
print('Area: ', area)

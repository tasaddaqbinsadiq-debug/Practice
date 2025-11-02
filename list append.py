# ==========================
# Task 1: List Basics
# ==========================

fruits = ['apple', 'banana', 'cherry', 'mango', 'orange']

# Print first and last elements
print(f"First fruit: {fruits[0]} and Last fruit: {fruits[-1]}")

# Add a new fruit
fruits.append('grape')
print("After adding grape:", fruits)

# Remove 'banana'
fruits.remove('banana')
print("After removing banana:", fruits)

# Print list length
print("Total number of fruits:", len(fruits))

print("-" * 40)


# ==========================
# Task 2: Loops with Lists
# ==========================

# Print each fruit in uppercase
print("Fruits in uppercase:")
for fruit in fruits:
    print(fruit.upper())

# Create a list of fruits with names longer than 5 letters
long_fruits = []
for fruit in fruits:
    if len(fruit) > 5:
        long_fruits.append(fruit)

print("Fruits with names longer than 5 letters:", long_fruits)

print("-" * 40)


# ==========================
# Task 3: Numerical Lists and Loops
# ==========================

# Create a list of numbers 1 to 20
numbers = list(range(1, 21))

# Print all even numbers
print("Even numbers from 1 to 20:")
for num in numbers:
    if num % 2 == 0:
        print(num, end=" ")
print()  # newline

# Calculate the sum of numbers divisible by 3
sum_div3 = 0
for num in numbers:
    if num % 3 == 0:
        sum_div3 += num

print("Sum of numbers divisible by 3:", sum_div3)

# Print numbers in reverse order using a while loop
print("Numbers in reverse order:")
i = len(numbers) - 1
while i >= 0:
    print(numbers[i], end=" ")
    i -= 1

print("\n" + "-" * 40)


# ==========================
# Task 4: Nested Loops
# ==========================

colors = ["red", "green", "blue"]
objects = ["car", "house", "shirt"]

print("Color and object combinations:")
for color in colors:
    for obj in objects:
        print(color, obj)

print("-" * 40)


# ==========================
# Task 5: Bonus Challenge 🌟
# ==========================

print("Enter 5 numbers:")

user_numbers = []
for i in range(5):
    num = int(input(f"Enter number {i + 1}: "))
    user_numbers.append(num)

# Find largest, smallest, and average
largest = max(user_numbers)
smallest = min(user_numbers)
average = sum(user_numbers) / len(user_numbers)

print("Numbers entered:", user_numbers)
print("Largest number:", largest)
print("Smallest number:", smallest)
print("Average:", average)


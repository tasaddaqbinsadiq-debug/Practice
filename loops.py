# ===========================================
# 🧠 PYTHON LOOP PRACTICE PROGRAM
# Covers: for loops, while loops, nested loops, and logic patterns
# ===========================================

# -------------------------------------------
# 1️⃣ Print numbers from 1 to 10
# -------------------------------------------
print("\n=== 1️⃣ Print numbers from 1 to 10 ===")
for i in range(1, 11):
    print(i, end=" ")

# -------------------------------------------
# 2️⃣ Sum of first 10 natural numbers
# -------------------------------------------
print("\n\n=== 2️⃣ Sum of first 10 natural numbers ===")
total = 0
for i in range(1, 11):
    total += i
print("Sum =", total)

# -------------------------------------------
# 3️⃣ Print even numbers from 1 to 20
# -------------------------------------------
print("\n=== 3️⃣ Even numbers from 1 to 20 ===")
for i in range(1, 21):
    if i % 2 == 0:
        print(i, end=" ")

# -------------------------------------------
# 4️⃣ Multiplication table of 5
# -------------------------------------------
print("\n\n=== 4️⃣ Multiplication Table of 5 ===")
for i in range(1, 11):
    print(f"5 x {i} = {5 * i}")

# -------------------------------------------
# 5️⃣ Count digits in a number
# -------------------------------------------
print("\n\n=== 5️⃣ Count digits in a number ===")
num = int(input("Enter a number: "))
count = 0
temp = abs(num)
if temp == 0:
    count = 1
while temp > 0:
    count += 1
    temp //= 10
print("Number of digits:", count)

# -------------------------------------------
# 6️⃣ Print all elements of a list
# -------------------------------------------
print("\n=== 6️⃣ Print all elements of a list ===")
fruits = ["apple", "banana", "cherry", "mango"]
for fruit in fruits:
    print(fruit)

# -------------------------------------------
# 7️⃣ Find the largest number in a list
# -------------------------------------------
print("\n=== 7️⃣ Find the largest number in a list ===")
numbers = [5, 2, 8, 1, 9]
largest = numbers[0]
for n in numbers:
    if n > largest:
        largest = n
print("Largest number:", largest)

# -------------------------------------------
# 8️⃣ Count positive and negative numbers
# -------------------------------------------
print("\n=== 8️⃣ Count positive and negative numbers ===")
nums = [2, -4, 6, -1, 0, 7]
pos, neg, zero = 0, 0, 0
for n in nums:
    if n > 0:
        pos += 1
    elif n < 0:
        neg += 1
    else:
        zero += 1
print(f"Positive: {pos}, Negative: {neg}, Zeros: {zero}")

# -------------------------------------------
# 9️⃣ Numbers divisible by both 2 and 3 (1–30)
# -------------------------------------------
print("\n=== 9️⃣ Numbers divisible by both 2 and 3 (1–30) ===")
for i in range(1, 31):
    if i % 2 == 0 and i % 3 == 0:
        print(i, end=" ")

# -------------------------------------------
# 🔟 Reverse a string using a loop
# -------------------------------------------
print("\n\n=== 🔟 Reverse a string using a loop ===")
text = "python"
reversed_text = ""
for ch in text:
    reversed_text = ch + reversed_text
print("Original:", text)
print("Reversed:", reversed_text)

# -------------------------------------------
# 1️⃣1️⃣ Print a triangle of stars
# -------------------------------------------
print("\n=== 1️⃣1️⃣ Triangle of Stars ===")
for i in range(1, 6):
    print("*" * i)

# -------------------------------------------
# 1️⃣2️⃣ Print a square pattern of numbers
# -------------------------------------------
print("\n=== 1️⃣2️⃣ Square Pattern of Numbers ===")
for i in range(1, 5):
    print(str(i) * 4)

# -------------------------------------------
# 1️⃣3️⃣ Multiplication tables from 1 to 5
# -------------------------------------------
print("\n=== 1️⃣3️⃣ Multiplication Tables from 1 to 5 ===")
for i in range(1, 6):
    print(f"\n--- Table of {i} ---")
    for j in range(1, 11):
        print(f"{i} x {j} = {i * j}")

# -------------------------------------------
# 1️⃣4️⃣ Sum of digits of a number using while loop
# -------------------------------------------
print("\n=== 1️⃣4️⃣ Sum of digits of a number ===")
num = int(input("Enter a number: "))
sum_digits = 0
temp = abs(num)
while temp > 0:
    sum_digits += temp % 10
    temp //= 10
print("Sum of digits:", sum_digits)

# -------------------------------------------
# 1️⃣5️⃣ Fibonacci sequence up to n terms
# -------------------------------------------
print("\n=== 1️⃣5️⃣ Fibonacci sequence ===")
n = int(input("Enter number of terms: "))
a, b = 0, 1
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b

# -------------------------------------------
# 1️⃣6️⃣ Factorial of a number
# -------------------------------------------
print("\n\n=== 1️⃣6️⃣ Factorial of a number ===")
num = int(input("Enter a number: "))
if num < 0:
    print("Factorial needs a non-negative integer.")
else:
    fact = 1
    for i in range(1, num + 1):
        fact *= i
    print(f"Factorial of {num} is {fact}")

# -------------------------------------------
# 1️⃣7️⃣ Check if a number is prime
# -------------------------------------------
print("\n=== 1️⃣7️⃣ Check if a number is prime ===")
num = int(input("Enter a number: "))
is_prime = True
if num <= 1:
    is_prime = False
else:
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            is_prime = False
            break
print(f"{num} is Prime? {is_prime}")

# -------------------------------------------
# 1️⃣8️⃣ Display all odd numbers from a list using while loop
# -------------------------------------------
print("\n=== 1️⃣8️⃣ Display odd numbers from list ===")
nums = [3, 8, 11, 14, 17, 22]
i = 0
while i < len(nums):
    if nums[i] % 2 != 0:
        print(nums[i], end=" ")
    i += 1

# -------------------------------------------
# 1️⃣9️⃣ Count vowels in a string
# -------------------------------------------
print("\n\n=== 1️⃣9️⃣ Count vowels in a string ===")
text = input("Enter a string: ").lower()
count = 0
for ch in text:
    if ch in "aeiou":
        count += 1
print("Number of vowels:", count)

# -------------------------------------------
# 2️⃣0️⃣ Print pattern of numbers
# -------------------------------------------
print("\n=== 2️⃣0️⃣ Number Pattern ===")
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end="")
    print()

# ===========================================
# ✅ END OF PROGRAM
# ===========================================

# ===========================================
# 🧠 PYTHON SWAPPING PRACTICE PROGRAM
# Covers: Numbers, Lists, Strings, Dictionaries
# ===========================================

# -------------------------------------------
# 1️⃣ Swap Two Numbers (Using Temporary Variable)
# -------------------------------------------
print("\n=== 1️⃣ Swap Two Numbers (Using Temporary Variable) ===")

a = 5
b = 10
print("Before swapping: a =", a, ", b =", b)

temp = a
a = b
b = temp

print("After swapping: a =", a, ", b =", b)


# -------------------------------------------
# 2️⃣ Swap Two Numbers (Without Third Variable)
# -------------------------------------------
print("\n=== 2️⃣ Swap Two Numbers (Without Third Variable) ===")

a = 5
b = 10
print("Before swapping: a =", a, ", b =", b)

a, b = b, a
print("After swapping: a =", a, ", b =", b)


# -------------------------------------------
# 3️⃣ Swap First and Last Elements in a List
# -------------------------------------------
print("\n=== 3️⃣ Swap First and Last Elements in a List ===")

nums = [10, 20, 30, 40]
print("Before:", nums)

nums[0], nums[-1] = nums[-1], nums[0]
print("After:", nums)


# -------------------------------------------
# 4️⃣ Swap Any Two Elements in a List (by Index)
# -------------------------------------------
print("\n=== 4️⃣ Swap Any Two Elements in a List (by Index) ===")

nums = [5, 10, 15, 20]
print("Original list:", nums)

index1 = int(input("Enter first index (0–3): "))
index2 = int(input("Enter second index (0–3): "))

if 0 <= index1 < len(nums) and 0 <= index2 < len(nums):
    nums[index1], nums[index2] = nums[index2], nums[index1]
    print("After swapping:", nums)
else:
    print("Choose indexes from 0 to 3.")


# -------------------------------------------
# 5️⃣ Swap First Half and Second Half of a List
# -------------------------------------------
print("\n=== 5️⃣ Swap First Half and Second Half of a List ===")

nums = [1, 2, 3, 4, 5, 6]
print("Before:", nums)

mid = len(nums) // 2
nums = nums[mid:] + nums[:mid]

print("After:", nums)


# -------------------------------------------
# 6️⃣ Swap the Case of a String
# -------------------------------------------
print("\n=== 6️⃣ Swap the Case of a String ===")

text = "PyThOn"
print("Original text:", text)

# Method 1 – Using built-in swapcase()
swapped = text.swapcase()
print("Using swapcase():", swapped)

# Method 2 – Using loop
result = ""
for ch in text:
    if ch.islower():
        result += ch.upper()
    else:
        result += ch.lower()

print("Using loop:", result)


# -------------------------------------------
# 7️⃣ Swap Keys and Values in a Dictionary
# -------------------------------------------
print("\n=== 7️⃣ Swap Keys and Values in a Dictionary ===")

data = {'a': 1, 'b': 2, 'c': 3}
print("Original:", data)

swapped = {value: key for key, value in data.items()}
print("Swapped:", swapped)


# -------------------------------------------
# 8️⃣ Swap Word Positions in a Sentence
# -------------------------------------------
print("\n=== 8️⃣ Swap Word Positions in a Sentence ===")

sentence = "Hello World Python"
print("Original:", sentence)

words = sentence.split()
words.reverse()
new_sentence = " ".join(words)

print("Swapped sentence:", new_sentence)


# -------------------------------------------
# 9️⃣ Cyclic Swap of Three Numbers
# -------------------------------------------
print("\n=== 9️⃣ Cyclic Swap of Three Numbers ===")

a = 1
b = 2
c = 3
print("Before swapping: a =", a, ", b =", b, ", c =", c)

a, b, c = c, a, b
print("After swapping: a =", a, ", b =", b, ", c =", c)

# ===========================================
# ✅ END OF PROGRAM
# ===========================================

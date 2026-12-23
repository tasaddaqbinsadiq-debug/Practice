text = input("Enter the string: ")
count = 0
last = ""

for char in text:
    if char != last:
        if count > 0:
            print(last + str(count), end="")
        last = char
        count = 0
    count += 1

if count > 0:
    print(last + str(count), end="")
print()

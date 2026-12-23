sentence = input("Enter a sentence: ")
char = input("Enter one character: ")

if len(char) != 1:
    print("Enter exactly one character.")
    raise SystemExit

first = -1
last = -1
for index in range(len(sentence)):
    if sentence[index] == char:
        if first == -1:
            first = index
        last = index

if first == -1:
    print("No occurrence found.")
else:
    print("First occurrence:", first)
    print("Last occurrence:", last)

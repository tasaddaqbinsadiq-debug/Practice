number = int(input("Enter a positive integer: "))
if number <= 0:
    print("Enter a positive integer.")
    raise SystemExit

seen = set()
current = number
while current != 1 and current not in seen:
    seen.add(current)
    total = 0
    for digit in str(current):
        total += int(digit) ** 2
    current = total

if current == 1:
    print(f"{number} is happy after {len(seen)} steps.")
else:
    print(f"{number} is not happy. The sequence repeats at {current}.")

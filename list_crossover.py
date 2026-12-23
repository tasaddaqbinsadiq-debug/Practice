import random

# Input number of ingredients
n = int(input("Enter the number of ingredients in each list: "))

if n <= 0:
    print("Enter at least one ingredient.")
    raise SystemExit

# Input the two ingredient lists
list1 = input(f"Enter {n} ingredients for list 1 (separated by spaces): ").split()
list2 = input(f"Enter {n} ingredients for list 2 (separated by spaces): ").split()

# Check if both lists are of equal length
if len(list1) != n or len(list2) != n:
    print("Error: Both lists must have the same number of ingredients.")
    raise SystemExit

# Step 1: Crossover
mid = n // 2
new_list = list1[:mid] + list2[mid:]
print("\nAfter Step 1 (Crossover):")
print(new_list)

# Step 2: Mutation
idx = random.randint(0, n - 1)
new_value = f"NewItem{random.randint(1, 100)}"  # random placeholder ingredient
new_list[idx] = new_value
#print the list
print("\nAfter Step 2 (Mutation):")
print(new_list)

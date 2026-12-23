def bubble_sort(arr):
    n = len(arr)
    # Traverse through all list elements
    for i in range(n):
        # Last i elements are already in place
        for j in range(0, n - i - 1):
            # Swap if the element found is greater than the next element
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

# Take input from the user
input_str = input("Enter numbers separated by spaces: ")
# Convert input string to a list of integers (without using built-in map or sorted)
no = []
temp = ""
for char in input_str + " ":  # Add a space to process the last number
    if char != " ":
        temp += char
    else:
        if temp:
            no.append(int(temp))
            temp = ""

print("Unsorted list:", no)

bubble_sort(no)

print("Sorted list:", no)

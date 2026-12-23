from math import isclose


# Check for an arithmetic sequence
def check_arithmetic(sequence):
    if len(sequence) < 2:
        return False
    #check common difference
    common_difference = sequence[1] - sequence[0]
    for i in range(1, len(sequence) - 1):
        if not isclose(sequence[i + 1] - sequence[i], common_difference, abs_tol=1e-12):
            return False
    return True

# Check for a geometric sequence
def check_geometric(sequence):
    if len(sequence) < 2:
        return False

    if sequence[0] == 0:
        # Only valid if all elements are zero
        return all(x == 0 for x in sequence)
    #check common ratio
    common_ratio = sequence[1] / sequence[0]
    for i in range(1, len(sequence) - 1):
        if sequence[i] == 0:
            if sequence[i + 1] != 0:
                return False
        elif not isclose(sequence[i + 1] / sequence[i], common_ratio, abs_tol=1e-12):
            return False
    return True

#classify the sequence
def classify_sequence(sequence):
    if check_arithmetic(sequence):
        return "Arithmetic sequence"
    elif check_geometric(sequence):
        return "Geometric sequence"
    else:
        return "Neither Arithmetic nor Geometric sequence"

# Input and result
input_sequence = list(map(float, input("Enter a sequence of numbers separated by spaces: ").split()))
result = classify_sequence(input_sequence)
print(result)

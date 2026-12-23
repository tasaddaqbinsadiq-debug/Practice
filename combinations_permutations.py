# Gets value of n and r
n = int(input("Enter the value of n: "))
r = int(input("Enter the value of r: "))

# Check for invalid Input
if n < 0 or r < 0 or r > n:
    print('Invalid Input')

else:
    # Initialize n! r! and (n-r)!
    n_fac = 1
    r_fac = 1
    nr_fac = 1

    # Gets n!
    for i in range(n):
        n_fac *= (i+1)

    # Gets r!
    for i in range(r):
        r_fac *= (i+1)

    # Gets (n-r)!
    for i in range(n-r):
        nr_fac *= (i+1)

    # Calculates Combinations and permutations
    comb = n_fac // (r_fac * nr_fac)

    perm = n_fac // nr_fac

    # Prints Combinations and Permutations
    print('Combinations: ', comb)
    print('Permutations: ', perm)

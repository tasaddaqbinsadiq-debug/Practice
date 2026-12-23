# Initialize deposit amount
p = 1000

# Initialize rest variables
n = 1
a = 0
r = 5 / 100

# Prints Heading (Year and Amount on Deposit)
print("Year        Amount on Deposit")

# Calculates and prints interest deposit amount with interest per year
while(n < 11):
   a  = p * (1 + r)**n
   print(f"{n:>4} {a:>24.2f}")
   n += 1

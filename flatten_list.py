# Initialize the list
c_list = [[1,2,3],[4,5],[6],[2,3,4,6,71,213,45,36]]

# Initialize new list for adding
n_list = []

# Make new list
for i in c_list:
    for j in i:
        n_list.append(j)

# Print list
print(n_list)

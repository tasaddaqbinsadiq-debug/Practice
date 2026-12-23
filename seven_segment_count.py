# GET THE CODE
code = input("Enter the string code: ")
#assign dash
dash = 0
#create loop
for i in code:
     if i == '0' :
         dash += 6
     elif i == '1' :
         dash += 2
     elif i == '2' :
         dash += 5
     elif i == '3' :
         dash += 5
     elif i == '4' :
         dash += 4
     elif i == '5' :
         dash += 5
     elif i == '6' :
         dash += 6
     elif i == '7' :
         dash += 3
     elif i == '8' :
         dash += 7
     elif i == '9' :
         dash += 6
     else:
       print(f"Invalid character '{i}' ignored.")

#print the dashes
print("Dash = ",dash)

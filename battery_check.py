#Get battery percentage from user
battery_percent = int(input("Enter the battery percentage: "))

#verify and check battery percentage
if battery_percent < 0 or battery_percent > 100:
    print("Invalid battery percentage. Please enter a value between 0 and 100.")

elif battery_percent <= 5:
    print("Status : Critically Low")

elif battery_percent <= 20:
    print("Status : Low Battery")

elif battery_percent <= 80:
    print("Status : Normal")

else:
    print("Status : Fully Charged")
#END

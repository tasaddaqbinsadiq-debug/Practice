# Get the item type from the user
item_type = int(input('Enter Item type number(Dozen Eggs(0), Bread(1), Butter(2), Jam(3)):'))

# Get the item quantity from the user
quantity = int(input('Enter Item  quantity:'))

# Check item type and print payment accordingly
if quantity < 0:
    print('Invalid quantity')
elif item_type == 0:
    print('Payment:', quantity * 300)
elif item_type == 1:
    print('Payment:', quantity * 200)
elif item_type == 2:
    print('Payment:', quantity * 400)
elif item_type == 3:
    print('Payment:', quantity * 400)
else:
    print('Invalid item type')

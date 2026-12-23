# Get temperature and humidity
temp = int(input('Enter Temperature:'))
hum = int(input('Enter Humidity:'))

# Check Conditions and give day type
if temp > 35 and (50 <= hum <= 60):
    print('Hot Day')
elif (25 <= temp <= 35)and (35 <= hum <= 50):
    print('Pleasant Day')
elif temp < 25 and hum < 50:
    print('Cool Day')
else:
    print('No Data')

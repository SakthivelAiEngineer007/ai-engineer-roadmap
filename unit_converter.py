def km_to_miles(km):
    return km * 0.621371


def celsius_to_fahrenheit(celsius):
    fahrenheit = celsius * 9/5
    return fahrenheit + 32


def kg_to_pounds(kg):
    pounds = kg * 2.20462
    return pounds


def mtrs_to_feet(mtrs):
    feet = mtrs * 3.28084
    return feet


def lit_to_gallons(lit):
    gallons = lit * 0.264172
    return gallons


print('1.Convert Km to Miles')
print('2.Convert Celsius to Fahrenheit')
print('3.Kilograms to pounds')
print('4.Metres to feet')
print('5.Litres to US gallons')

try:
    userType = int(input('Please select any option of conversion :'))
    inputValue = float(input('Please Enter the value:'))
    if userType == 1:
        print(f"The Miles is {km_to_miles(inputValue):.2f}")
    elif userType == 2:
        print(f"The Fahrenheit is {celsius_to_fahrenheit(inputValue):.2f}")
    elif userType == 3:
        print(f"The Pounds is {kg_to_pounds(inputValue):.2f}")
    elif userType == 4:
        print(f"The Feet is {mtrs_to_feet(inputValue):.2f}")
    elif userType == 5:
        print(f"The Gallons is {lit_to_gallons(inputValue):.2f}")
    else:
        print('Please choose an option from 1 to 5')
except ValueError:
    print('Please type a number')

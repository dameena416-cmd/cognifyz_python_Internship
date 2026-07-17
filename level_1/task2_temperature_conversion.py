temp = float(input("Enter the temperature: "))

unit = input("Enter the unit (C/F): ")

if unit == "C" or unit == "c":
    fahrenheit = (temp * 9/5) + 32
    print("Temperature in Fahrenheit:", fahrenheit)

elif unit == "F" or unit == "f":
    celsius = (temp - 32) * 5/9
    print("Temperature in Celsius:", celsius)

else:
    print("Invalid Unit! Please enter C or F.")
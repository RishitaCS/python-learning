'''Write a python program using function to convert Celsius to Fahrenheit.'''

def CelsiusToFahrenheit(temp_celsius):
    temp_fahrenheit = temp_celsius*9/5+32
    return temp_fahrenheit

temp_celsius = 12
print(CelsiusToFahrenheit(temp_celsius))

ABSOLUTE_ZERO_C = -273.15
def temp_conv(celcius: float) -> tuple[float, float]:
    if celcius < ABSOLUTE_ZERO_C:
        raise ValueError('Temperature cannot be below absolute zero (-273.15 °C)')
    fahrenheit = ((9*celcius)/5)+32
    kelvin = celcius+273.15
    return fahrenheit, kelvin

try:
    celcius = float(input('Temperature in celcius: '))
    fahrenheit, kelvin = temp_conv(celcius)
    print(f'{celcius:.2f} °C = {fahrenheit:.2f} °F = {kelvin:.2f} K')
except ValueError as err:
    print(f'Invalid Input: {err}')
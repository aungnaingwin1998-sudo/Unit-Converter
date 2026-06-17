
# Function to convert length units (base unit: meter)
def convert_length(amount, source_unit, target_unit):
    conversion_factors = {
        "km": 1000,
        "m": 1,
        "cm": 0.01,
        "mm": 0.001
    }
    return amount * conversion_factors[source_unit] / conversion_factors[target_unit]


# Function to convert weight units (base unit: kilogram)
def convert_weight(amount, source_unit, target_unit):
    conversion_factors = {
        "kg": 1,
        "g": 0.001,
        "mg": 0.000001,
        "lb": 0.453592
    }
    return amount * conversion_factors[source_unit] / conversion_factors[target_unit]


# Function to convert temperature units
def convert_temperature(amount, source_unit, target_unit):
    if source_unit == target_unit:
        return amount

    if source_unit == "celsius":
        temp_celsius = amount
    elif source_unit == "fahrenheit":
        temp_celsius = (amount - 32) * 5 / 9
    elif source_unit == "kelvin":
        temp_celsius = amount - 273.15

    if target_unit == "celsius":
        return temp_celsius
    elif target_unit == "fahrenheit":
        return (temp_celsius * 9 / 5) + 32
    elif target_unit == "kelvin":
        return temp_celsius + 273.15
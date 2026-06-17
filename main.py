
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
    

print("===================================")
print("        UNIT CONVERTER")
print("===================================")

print("\nAvailable Conversions:")
print("1. Length → km, m, cm, mm")
print("2. Weight → kg, g, mg, lb")
print("3. Temperature → Celsius, Fahrenheit, Kelvin")

print("\n===================================\n")

length_units = ["km", "m", "cm", "mm"]
weight_units = ["kg", "g", "mg", "lb"]
temperature_units = ["celsius", "fahrenheit", "kelvin"]


while True:
    try:
        amount = float(input("Enter value: "))
        source_unit = input("From unit: ").strip().lower()
        target_unit = input("To unit: ").strip().lower()

        if source_unit in length_units and target_unit in length_units:
            result = convert_length(amount, source_unit, target_unit)

        elif source_unit in weight_units and target_unit in weight_units:
            result = convert_weight(amount, source_unit, target_unit)

        elif source_unit in temperature_units and target_unit in temperature_units:
            result = convert_temperature(amount, source_unit, target_unit)

        else:
            raise ValueError("Invalid unit category")

        print(f"\nResult: {amount} {source_unit} = {result:.4f} {target_unit}\n")

    except ValueError as e:
        print("Error:", e)

    print("-----------------------------------\n")
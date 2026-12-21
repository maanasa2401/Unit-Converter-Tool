
# UNIT CONVERTER TOOL
# CODTECH Internship - Task 1

def length_converter():
    print("\n--- Length Converter ---")
    print("1. Kilometer to Meter")
    print("2. Meter to Kilometer")
    print("3. Meter to Centimeter")
    print("4. Kilometer to Mile")

    choice = int(input("Enter your choice: "))
    value = float(input("Enter the value: "))

    if choice == 1:
        result = value * 1000
        print("Result:", result, "Meters")
    elif choice == 2:
        result = value / 1000
        print("Result:", result, "Kilometers")
    elif choice == 3:
        result = value * 100
        print("Result:", result, "Centimeters")
    elif choice == 4:
        result = value * 0.621371
        print("Result:", result, "Miles")
    else:
        print("Invalid choice")


def weight_converter():
    print("\n--- Weight Converter ---")
    print("1. Kilogram to Gram")
    print("2. Gram to Kilogram")
    print("3. Kilogram to Pound")

    choice = int(input("Enter your choice: "))
    value = float(input("Enter the value: "))

    if choice == 1:
        result = value * 1000
        print("Result:", result, "Grams")
    elif choice == 2:
        result = value / 1000
        print("Result:", result, "Kilograms")
    elif choice == 3:
        result = value * 2.20462
        print("Result:", result, "Pounds")
    else:
        print("Invalid choice")


def temperature_converter():
    print("\n--- Temperature Converter ---")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Celsius to Kelvin")

    choice = int(input("Enter your choice: "))
    value = float(input("Enter the temperature: "))

    if choice == 1:
        result = (value * 9/5) + 32
        print("Result:", result, "Fahrenheit")
    elif choice == 2:
        result = (value - 32) * 5/9
        print("Result:", result, "Celsius")
    elif choice == 3:
        result = value + 273.15
        print("Result:", result, "Kelvin")
    else:
        print("Invalid choice")


def time_converter():
    print("\n--- Time Converter ---")
    print("1. Hours to Minutes")
    print("2. Minutes to Seconds")
    print("3. Hours to Seconds")

    choice = int(input("Enter your choice: "))
    value = float(input("Enter the value: "))

    if choice == 1:
        result = value * 60
        print("Result:", result, "Minutes")
    elif choice == 2:
        result = value * 60
        print("Result:", result, "Seconds")
    elif choice == 3:
        result = value * 3600
        print("Result:", result, "Seconds")
    else:
        print("Invalid choice")


# Main Program
while True:
    print("\n================================")
    print("       UNIT CONVERTER TOOL")
    print("================================")
    print("1. Length Conversion")
    print("2. Weight Conversion")
    print("3. Temperature Conversion")
    print("4. Time Conversion")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        length_converter()
    elif choice == "2":
        weight_converter()
    elif choice == "3":
        temperature_converter()
    elif choice == "4":
        time_converter()
    elif choice == "5":
        print("Thank you for using Unit Converter!")
        break
    else:
        print("Invalid choice! Try again.")

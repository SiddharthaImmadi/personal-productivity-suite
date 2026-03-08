def length_converter():
    print("\nLength Converter")
    print("1. Kilometers → Meters")
    print("2. Meters → Kilometers")
    print("3. Inches → Centimeters")
    print("4. Centimeters → Inches")
    print("5. Feet → Inches")
    print("6. Inches → Feet")

    choice = input("Enter choice: ")

    try:
        value = float(input("Enter value: "))
    except ValueError:
        print("Invalid input!")
        return

    if choice == "1":
        print(f"{value} km = {round(value * 1000)} meters")

    elif choice == "2":
        print(f"{value} meters = {round(value / 1000)} km")

    elif choice == "3":
        print(f"{value} inches = {round(value * 2.54)} cm")

    elif choice == "4":
        print(f"{value} cm = {round(value / 2.54)} inches")
        

    elif choice == "5":
        print(f"{value} feet = {round(value * 12)} inches")

    elif choice == "6":
        print(f"{value} inches = {round(value / 12)} feet")

    else:

        print("Invalid choice")

def weight_converter():
    print("\nWeight Converter")
    print("1. Kilograms → Grams")
    print("2. Grams → Kilograms")

    choice = input("Enter choice: ")

    try:
        value = float(input("Enter value: "))
    except ValueError:
        print("Invalid input!")
        return

    if choice == "1":
        print(f"{value} kg = {value * 1000} grams")

    elif choice == "2":
        print(f"{value} grams = {value / 1000} kg")

    else:
        print("Invalid choice")


def temperature_converter():
    print("\nTemperature Converter")
    print("1. Celsius → Fahrenheit")
    print("2. Fahrenheit → Celsius")

    choice = input("Enter choice: ")

    try:
        value = float(input("Enter temperature: "))
    except ValueError:
        print("Invalid input!")
        return

    if choice == "1":
        result = (value * 9/5) + 32
        print(f"{value}°C = {round(result,2)}°F")

    elif choice == "2":
        result = (value - 32) * 5/9
        print(f"{value}°F = {round(result,2)}°C")

    else:
        print("Invalid choice")


def run_unit_converter():

    while True:

        print("\n===== UNIT CONVERTER =====")
        print("1. Length Converter")
        print("2. Weight Converter")
        print("3. Temperature Converter")
        print("4. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            length_converter()

        elif choice == "2":
            weight_converter()

        elif choice == "3":
            temperature_converter()

        elif choice == "4":
            break

        else:
            print("Invalid choice!")
if __name__ == "__main__":
    run_unit_converter()
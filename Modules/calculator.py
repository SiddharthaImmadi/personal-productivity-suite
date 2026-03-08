# modules/calculator.py

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b


def power(a, b):
    return a ** b


def modulus(a, b):
    return a % b


def percentage(a, b):
    return (a * b) / 100


def get_numbers():
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        return a, b
    except ValueError:
        print("Invalid input! Please enter numeric values.")
        return None, None


def format_result(result):
    if isinstance(result, (int, float)):
        result = round(result, 10)  # remove floating precision errors
        if result == int(result):
            return int(result)
    return result
def run_calculator():
    while True:
        print("\n===== Calculator =====")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Power")
        print("6. Modulus")
        print("7. Percentage")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "8":
            print("Exiting Calculator...")
            break

        if choice in ["1","2","3","4","5","6","7"]:

            a, b = get_numbers()

            if a is None:
                continue

            if choice == "1":
                result = add(a, b)

            elif choice == "2":
                result = subtract(a, b)

            elif choice == "3":
                result = multiply(a, b)

            elif choice == "4":
                result = divide(a, b)

            elif choice == "5":
                result = power(a, b)

            elif choice == "6":
                result = modulus(a, b)

            elif choice == "7":
                result = percentage(a, b)

            if isinstance(result, str):
                print(result)
            else:
                print("Result:", format_result(result))

        else:
            print("Invalid choice! Please select a valid option.")


if __name__ == "__main__":
    run_calculator()
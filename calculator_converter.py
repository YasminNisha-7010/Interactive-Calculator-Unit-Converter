
def calculator():
    print("\n--- BASIC CALCULATOR ---")

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")

        operator = input("Choose operation: ")

        if operator == "1":
            print("Result:", num1 + num2)
        elif operator == "2":
            print("Result:", num1 - num2)
        elif operator == "3":
            print("Result:", num1 * num2)
        elif operator == "4":
            if num2 != 0:
                print("Result:", num1 / num2)
            else:
                print("Cannot divide by zero!")
        else:
            print("Invalid operation!")

    except ValueError:
        print("Please enter valid numbers!")


def km_to_miles():
    try:
        km = float(input("Enter distance in kilometres: "))
        miles = km * 0.621371
        print("Distance in miles:", round(miles, 2))
    except ValueError:
        print("Please enter a valid number!")


def celsius_to_fahrenheit():
    try:
        celsius = float(input("Enter temperature in Celsius: "))
        fahrenheit = (celsius * 9 / 5) + 32
        print("Temperature in Fahrenheit:", round(fahrenheit, 2))
    except ValueError:
        print("Please enter a valid number!")


def main():
    while True:
        print("\n===== INTERACTIVE CALCULATOR & UNIT CONVERTER =====")
        print("1. Basic Calculator")
        print("2. Kilometres to Miles")
        print("3. Celsius to Fahrenheit")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            calculator()
        elif choice == "2":
            km_to_miles()
        elif choice == "3":
            celsius_to_fahrenheit()
        elif choice == "4":
            print("Thank you for using our program!")
            break
        else:
            print("Invalid choice! Please enter 1 to 4.")


main()

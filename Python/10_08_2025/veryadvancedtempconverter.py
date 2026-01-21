def celsius_to_fahrenheit(c):
    return (9/5) * c + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def get_temperature(prompt):
    while True:
        try:
            temp = float(input(prompt))
            return temp
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def main():
    print("Temperature Converter")
    print("---------------------")
    print("1: Convert Celsius to Fahrenheit")
    print("2: Convert Fahrenheit to Celsius")

    while True:
        choice = input("Enter 1 or 2 to choose the conversion type (or 'q' to quit): ").strip()
        if choice.lower() == 'q':
            print("Exiting the program. Goodbye!")
            break
        if choice not in ['1', '2']:
            print("Invalid choice. Please enter 1 or 2.")
            continue

        if choice == '1':
            c = get_temperature("Enter temperature in Celsius: ")
            f = celsius_to_fahrenheit(c)
            print(f"{c}°C is equal to {round(f, 2)}°F\n")
        else:
            f = get_temperature("Enter temperature in Fahrenheit: ")
            c = fahrenheit_to_celsius(f)
            print(f"{f}°F is equal to {round(c, 2)}°C\n")

if __name__ == "__main__":
    main()

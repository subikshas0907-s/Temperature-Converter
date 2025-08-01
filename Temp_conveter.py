def temperature_converter():
    print("🌡 Temperature Converter 🌡")
    print("Options:")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Celsius to Kelvin")
    print("4. Kelvin to Celsius")
    print("5. Fahrenheit to Kelvin")
    print("6. Kelvin to Fahrenheit")
    print("7. Exit")

    while True:
        choice = input("\nEnter your choice (1-7): ")

        if choice == '7':
            print("Exiting the converter. Goodbye! 👋")
            break

        try:
            temp = float(input("Enter temperature: "))

            if choice == '1':
                # Celsius to Fahrenheit: F = (C × 9/5) + 32
                converted = (temp * 9/5) + 32
                print(f"{temp}°C = {converted}°F")
            elif choice == '2':
                # Fahrenheit to Celsius: C = (F − 32) × 5/9
                converted = (temp - 32) * 5/9
                print(f"{temp}°F = {converted}°C")
            elif choice == '3':
                # Celsius to Kelvin: K = C + 273.15
                converted = temp + 273.15
                print(f"{temp}°C = {converted}K")
            elif choice == '4':
                # Kelvin to Celsius: C = K − 273.15
                converted = temp - 273.15
                print(f"{temp}K = {converted}°C")
            elif choice == '5':
                # Fahrenheit to Kelvin: K = (F − 32) × 5/9 + 273.15
                converted = (temp - 32) * 5/9 + 273.15
                print(f"{temp}°F = {converted}K")
            elif choice == '6':
                # Kelvin to Fahrenheit: F = (K − 273.15) × 9/5 + 32
                converted = (temp - 273.15) * 9/5 + 32
                print(f"{temp}K = {converted}°F")
            else:
                print("❌ Invalid choice! Please enter 1-7.")

        except ValueError:
            print("❌ Invalid input! Please enter a number.")

# Run the converter
temperature_converter()

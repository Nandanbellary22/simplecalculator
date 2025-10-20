while True:
    print("Simple Calculator")
    print("1. Add")
    print("2. Subtract")    
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")
    choice = input("Choose an operation (1-5): ")
    if choice == '5':
        print("Exiting the calculator. Goodbye!")
        break   
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    if choice == '1':
        print(f"The result is: {num1 + num2}")
    elif choice == '2':
        print(f"The result is: {num1 - num2}")
    elif choice == '3':
        print(f"The result is: {num1 * num2}")
    elif choice == '4':
        if num2 != 0:
            print(f"The result is: {num1 / num2}")
        else:
            print("Error: Division by zero is not allowed.")
    else:
        print("Invalid choice. Please select a valid operation.")
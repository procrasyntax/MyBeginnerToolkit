# modules/calculator.py


def menu():
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Back to Main Menu")

    choice = input("Select an operation (1-5): ")
    return choice

def run():


    while True:

        choice = menu()

        if choice == '1':
            print("You selected Addition.")
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
                print(f"Result: {num1 + num2}")
            except ValueError:
                print("Invalid input. Please enter numeric values.")

        elif choice == '2':
            print("You selected Subtraction.")
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
                print(f"Result: {num1 - num2}")
            except ValueError:
                print("Invalid input. Please enter numeric values.")
        
        elif choice == '3':
            print("You selected Multiplication.")

            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
                print(f"Result: {num1 * num2}")
            except ValueError:
                print("Invalid input. Please enter numeric values.")
                continue
        
        elif choice == '4':
            print("You selected Division.")

            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
            except ValueError:
                print("Invalid input. Please enter numeric values.")
                continue

            if num2 != 0:
                print(f"Result: {num1 / num2}")
            else:
                print("Error: Division by zero is not allowed.")
        
        elif choice == '5':
            print("Returning to Main Menu.")
            break

if __name__ == "__main__":
    run()
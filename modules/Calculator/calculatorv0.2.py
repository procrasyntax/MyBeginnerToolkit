# modules/calculator.py

import math
from utils import get_number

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
            input_values = get_number()

            if len(input_values) < 2:
                print("Please enter at least two numbers for addition.")
                continue
            print("Result:", sum(input_values))
            

        elif choice == '2':
            print("You selected Subtraction.")
            input_values = get_number()

            if len(input_values) < 2:
                print("Please enter at least two numbers for subtraction.")
                continue

            result = input_values[0]

            for value in input_values[1:]:
                result -= value

            print("Result:", result)
        
        elif choice == '3':
            print("You selected Multiplication.")
            input_values = get_number()
            
            if len(input_values) < 2:
                print("Please enter at least two numbers for multiplication.")
                continue

            print("Result: ", math.prod(input_values))
            
        
        elif choice == '4':
            print("You selected Division.")
            input_values = get_number()

            if len(input_values) < 2:
                print("Please enter at least two numbers for division.")
                continue
            
            result = input_values[0]
            for value in input_values[1:]:
                if value == 0:
                    print("Error: Division by zero is not allowed.")
                    break
                result /= value
            else:
                print("Result:", result)
        
        elif choice == '5':
            print("Returning to Main Menu.")
            break

if __name__ == "__main__":
    run()
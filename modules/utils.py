def get_number():
    num = []

    while True:
        user_input = input("Enter a number (or type 'c' to clear, or type 'exit' to finish): ")
        if user_input.lower() == "exit":
            break
        if user_input.lower() == "c":
            num.clear()
            print("Cleared all numbers.")
            continue
        try:
            user_input = float(user_input)
        except ValueError:
            print("Invalid input. Please enter a numeric value.")
            continue
        num.append(user_input)
        print(num)
    return num
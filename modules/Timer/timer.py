# modules/timer.py

def menu():
    print("Please select an choice: ")
    print("1. Count up Timer")
    print("2. Count down Timer")
    print("3. Back to Main Menu")

def run():

    while True:
        menu()
        choice = input("Select an option (1-3): ")

        if choice == '1':
            print("Count up Timer selected.")
            print("Press 1 to start timer, 2 to stop timer, 3 to go back.")
            timer_running = False
            while True:
                command = input("Enter command (1 to start, 2 to stop, 3 to go back): ")
                if command == '1':
                    timer = 0
                    timer_running = True
                    print("Timer started. Press 2 to stop.")
                    while timer_running:
                        print(timer)
                        timer += 1
                elif command == '2':
                    timer_running = False
                    print(f"Timer stopped at {timer} seconds.")
                elif command == '3':
                    break
        elif choice == '2':
            print("Count down Timer selected.")
            try:
                countdown_time = int(input("Enter countdown time in seconds: "))
            except ValueError:
                print("Invalid input. Please enter an integer value.")
                continue
            print("Press 1 to start countdown, 2 to stop countdown, 3 to go back.")
            countdown_running = False
            while True:
                command = input("Enter command (1 to start, 2 to stop, 3 to go back): ")
                if command == '1':
                    countdown_running = True
                    print("Countdown started. Press 2 to stop.")
                    while countdown_running and countdown_time >= 0:
                        print(countdown_time)
                        countdown_time -= 1
                    if countdown_time < 0:
                        print("Countdown finished!")
                elif command == '2':
                    countdown_running = False
                    print(f"Countdown stopped at {countdown_time} seconds remaining.")
                elif command == '3':
                    break
        elif choice == '3':
            print("Returning to Main Menu.")
            break

if __name__ == "__main__":
    run()
# Main.py

from modules.Calculator import calculatorv0_2
from modules.Notes import notes
from modules.Timer import timer

def show_menu():
    print("\n=== My Toolkit v0.1 ===")
    print("1. Calculator")
    print("2. Notes")
    print("3. Timer")
    print("4. Quit")

def main():
    while True:
        show_menu()
        choice = input("Select an option: ").strip()

        if choice == '1':
            calculatorv0_2.run()
        elif choice == '2':
            notes.run()
        elif choice == '3':
            timer.run()
        elif choice == '4':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
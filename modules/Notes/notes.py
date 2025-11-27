# modules/notes.py

def menu():
    print("Notes module menu, please select an option:")
    print("1. View Notes")
    print("2. Add Note")
    print("3. Edit Note")
    print("4. Delete Note")
    print("5. Back to Main Menu")
    choice = input("Select an option (1-5): ")
    return choice

def run():
    notes = []

    while True:
        choice = menu()

        if choice == '1':
            print("Viewing Notes:")
            if not notes:
                print("No notes available.")
            else:
                for idx, note in enumerate(notes, start=1):
                    print(f"{idx}. {note}")
        elif choice == '2':
            note = input("Enter your note: ")
            notes.append(note)
            print("Note added.")
        elif choice == '3':
            try:
                note_index = int(input("Enter the note number to edit: "))
                if 1 <= note_index <= len(notes):
                    new_note = input("Enter the new note: ")
                    notes[note_index - 1] = new_note
                    print("Note updated.")
                else:
                    print("Invalid note number.")
            except ValueError:
                print("Please enter a valid number.")
        elif choice == '4':
            try:
                print("Current Notes:")
                for idx, note in enumerate(notes, start=1):
                    print(f"{idx}. {note}")
                note_index = int(input("Please enter the note number to delete: "))
                if 1 <= note_index <= len(notes):
                    removed_note = notes.pop(note_index - 1)
                    print(f"Deleted note: {removed_note}")
                    print("Updated Notes: ")
                    for idx, note in enumerate(notes, start=1):
                        print(f"{idx}. {note}")
                else:
                    print("Invalid note number.")
            except ValueError:
                print("Please enter a valid number.")
        elif choice == '5':
            print("Returning to Main Menu.")
            break
        else:
            print("Invalid choice. Please select a valid option.")
if __name__ == "__main__":
    run()
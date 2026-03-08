from Modules.calculator import run_calculator
from Modules.notes_manager import run_notes_manager
from Modules.timer import run_timer
from Modules.file_organizer import run_file_organizer
from Modules.unit_converter import run_unit_converter
from Modules.backup import run_backup
def main_menu():
    while True:
        print("\n===== Personal Productivity Suite =====")
        print("1. Calculator")
        print("2. Notes Manager")
        print("3. Timer")
        print("4. File Organizer")
        print("5. Unit Converter")
        print("6. Backup & Restore")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            run_calculator()
        elif choice == "2":
            run_notes_manager()
        elif choice == "3":
            run_timer()
        elif choice == "4":
            run_file_organizer()
        elif choice == "5":
            run_unit_converter()
        elif choice == "6":
            run_backup()
        elif choice == "7":
            print("Exiting Application...")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main_menu()
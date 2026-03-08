# Modules/backup.py

import os
import shutil
from datetime import datetime

DATA_FILE = os.path.join("data", "notes.json")
BACKUP_FOLDER = os.path.join("data", "backups")


def run_backup():
    while True:

        print("\n===== BACKUP & RESTORE =====")
        print("1. Create Backup")
        print("2. Restore Backup")
        print("3. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            create_backup()

        elif choice == "2":
            restore_backup()

        elif choice == "3":
            break

        else:
            print("Invalid choice!")
def create_backup():
    if not os.path.exists(DATA_FILE):
        print("No notes file found to backup.")
        return

    if not os.path.exists(BACKUP_FOLDER):
        os.makedirs(BACKUP_FOLDER)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    backup_name = f"notes_backup_{timestamp}.json"
    backup_path = os.path.join(BACKUP_FOLDER, backup_name)

    shutil.copy(DATA_FILE, backup_path)

    print(f"Backup created successfully: {backup_name}")


def restore_backup():
    if not os.path.exists(BACKUP_FOLDER):
        print("No backups available.")
        return

    backups = os.listdir(BACKUP_FOLDER)

    if not backups:
        print("No backup files found.")
        return

    print("\nAvailable Backups:")

    for i, file in enumerate(backups, start=1):
        print(f"{i}. {file}")

    try:
        choice = int(input("Select backup number to restore: "))
        selected_backup = backups[choice - 1]
    except (ValueError, IndexError):
        print("Invalid selection.")
        return

    backup_path = os.path.join(BACKUP_FOLDER, selected_backup)

    shutil.copy(backup_path, DATA_FILE)

    print("Backup restored successfully.")



if __name__ == "__main__":
    run_backup()
# modules/file_organizer.py

import os
import shutil


def organize_files():
    path = input("Enter folder path to organize: ")

    if not os.path.exists(path):
        print("Invalid path!")
        return

    file_types = {
        "Images": [".jpg", ".jpeg", ".png", ".gif"],
        "Documents": [".pdf", ".docx", ".txt"],
        "Videos": [".mp4", ".mkv", ".avi"],
        "Audio": [".mp3", ".wav"],
        "Archives": [".zip", ".rar"]
    }

    for file in os.listdir(path):

        file_path = os.path.join(path, file)

        if os.path.isfile(file_path):

            file_ext = os.path.splitext(file)[1].lower()

            moved = False

            for folder, extensions in file_types.items():

                if file_ext in extensions:

                    folder_path = os.path.join(path, folder)

                    if not os.path.exists(folder_path):
                        os.makedirs(folder_path)

                    shutil.move(file_path, os.path.join(folder_path, file))

                    print(f"Moved {file} -> {folder}")

                    moved = True
                    break

            if not moved:
                other_folder = os.path.join(path, "Others")

                if not os.path.exists(other_folder):
                    os.makedirs(other_folder)

                shutil.move(file_path, os.path.join(other_folder, file))

                print(f"Moved {file} -> Others")


def run_file_organizer():
    print("\n===== FILE ORGANIZER =====")

    organize_files()

    input("\nPress ENTER to return to main menu...")


if __name__ == "__main__":
    run_file_organizer()  
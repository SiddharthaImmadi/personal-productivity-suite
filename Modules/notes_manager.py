# modules/notes_manager.py

import json
import os
from datetime import datetime

DATA_FILE = os.path.join("data", "notes.json")


def load_notes():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []


def save_notes(notes):
    with open(DATA_FILE, "w") as f:
        json.dump(notes, f, indent=4)


def add_note():
    notes = load_notes()
    content = input("Enter note: ").strip()
    if not content:
        print("Note cannot be empty.")
        return

    note = {
        "id": len(notes) + 1,
        "content": content,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    notes.append(note)
    save_notes(notes)
    print("Note added successfully.")


def view_notes():
    notes = load_notes()
    if not notes:
        print("No notes available.")
        return

    print("\n--- Your Notes ---")
    for note in notes:
        print(f"[{note['id']}] {note['content']} ({note['created_at']})")


def search_notes():
    notes = load_notes()
    keyword = input("Enter keyword to search: ").lower()

    results = [n for n in notes if keyword in n["content"].lower()]

    if not results:
        print("No matching notes found.")
        return

    print("\n--- Search Results ---")
    for note in results:
        print(f"[{note['id']}] {note['content']} ({note['created_at']})")


def delete_note():
    notes = load_notes()
    try:
        note_id = int(input("Enter note ID to delete: "))
    except ValueError:
        print("Invalid ID.")
        return

    new_notes = [n for n in notes if n["id"] != note_id]

    if len(new_notes) == len(notes):
        print("Note not found.")
        return

    save_notes(new_notes)
    print("Note deleted successfully.")


def run_notes_manager():
    while True:
        print("\n===== Notes Manager =====")
        print("1. Add Note")
        print("2. View Notes")
        print("3. Search Notes")
        print("4. Delete Note")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_note()
        elif choice == "2":
            view_notes()
        elif choice == "3":
            search_notes()
        elif choice == "4":
            delete_note()
        elif choice == "5":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    run_notes_manager()  
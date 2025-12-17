import json
from datetime import date

FILE_NAME = "notes.json"


# ---------- File Handling ----------
def load_notes():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_notes(notes):
    with open(FILE_NAME, "w") as file:
        json.dump(notes, file, indent=4)


# ---------- Note Functions ----------
def add_note(notes):
    title = input("Title: ")
    content = input("Content: ")
    tags = input("Tags (comma separated): ").split(",")
    today = str(date.today())

    note = {
        "title": title,
        "content": content,
        "tags": [tag.strip() for tag in tags],
        "date": today
    }

    notes.append(note)
    print("Note added!")


def list_notes(notes):
    if not notes:
        print("No notes found.")
        return

    for i, note in enumerate(notes):
        print(f"\nNote #{i}")
        print("Title:", note["title"])
        print("Content:", note["content"])
        print("Tags:", ", ".join(note["tags"]))
        print("Date:", note["date"])


def search_notes(notes):
    keyword = input("Enter keyword: ").lower()

    for note in notes:
        if keyword in note["title"].lower() or keyword in note["content"].lower():
            print("\nTitle:", note["title"])
            print("Content:", note["content"])


def filter_by_tag(notes):
    tag = input("Enter tag: ").lower()

    for note in notes:
        if tag in [t.lower() for t in note["tags"]]:
            print("\nTitle:", note["title"])
            print("Content:", note["content"])


def edit_note(notes):
    list_notes(notes)
    index = int(input("Enter note number to edit: "))

    notes[index]["title"] = input("New title: ")
    notes[index]["content"] = input("New content: ")
    print("Note updated!")


def delete_note(notes):
    list_notes(notes)
    index = int(input("Enter note number to delete: "))
    notes.pop(index)
    print(" Note deleted!")


# ---------- Main Menu ----------
def main():
    notes = load_notes()

    while True:
        print("\n--- Personal Notebook ---")
        print("1. Add note")
        print("2. List notes")
        print("3. Search notes")
        print("4. Filter by tag")
        print("5. Edit note")
        print("6. Delete note")
        print("0. Exit")

        choice = input("Choose: ")

        if choice == "1":
            add_note(notes)
        elif choice == "2":
            list_notes(notes)
        elif choice == "3":
            search_notes(notes)
        elif choice == "4":
            filter_by_tag(notes)
        elif choice == "5":
            edit_note(notes)
        elif choice == "6":
            delete_note(notes)
        elif choice == "0":
            save_notes(notes)
            print("bye!")
            break
        else:
            print("Invalid choice. Try again.")


main()

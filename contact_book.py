# contact_book.py

class Contact:
    """Simple Contact class that holds name and phone number."""
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def __str__(self):
        return f"{self.name}: {self.phone}"


contacts = {}  # name -> Contact object


def show_menu():
    print("\n===== Contact Book =====")
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Save and Quit")


def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    contacts[name] = Contact(name, phone)
    print(f"{name} added successfully!")


def view_contacts():
    if not contacts:
        print("No contacts found.")
    else:
        print("\n--- All Contacts ---")
        for contact in contacts.values():
            print(contact)


def search_contact():
    name = input("Enter name to search: ")
    if name in contacts:
        print(f"Found: {contacts[name]}")
    else:
        print("Contact not found.")


def save_contacts(filename="contacts.txt"):
    try:
        with open(filename, "w") as f:
            for contact in contacts.values():
                f.write(f"{contact.name},{contact.phone}\n")
        print("Contacts saved. Goodbye!")
    except Exception as e:
        print("Error saving file:", e)


def load_contacts(filename="contacts.txt"):
    try:
        with open(filename, "r") as f:
            for line in f:
                name, phone = line.strip().split(",")
                contacts[name] = Contact(name, phone)
        print("Contacts loaded successfully.")
    except FileNotFoundError:
        print("No saved contacts found. Starting fresh.")
    except Exception as e:
        print("Error reading contacts file:", e)


# Main program loop
def main():
    load_contacts()

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            save_contacts()
            break
        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()

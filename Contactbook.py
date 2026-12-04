"""
Project Write-Up: Contact Book Console Application
--------------------------------------------------
Program Structure & Data Flow:
- Data Structure: A Python dictionary (`contacts`) is used as the central storage, 
  mapping unique contact names (keys) to phone numbers (values).
- Modular Functions: Each menu option is handled by a dedicated function (`add_contact`, 
  `view_contacts`, `search_contact`, `delete_contact`) that receives the `contacts` 
  dictionary as an argument and modifies or reads it in place.
- Control Flow: A `while True` loop in `main()` continuously displays the menu until 
  the user selects option 5 to break out of the loop.

Challenges & Solutions:
- Duplicate & Case-Sensitive Names: To prevent duplicates like "Alice" and "alice", 
  existing keys are compared in lowercase before adding a new contact.
- Invalid Inputs: `try/except` blocks catch `ValueError` exceptions when converting 
  menu selections to integers, and `.isdigit()` checks ensure phone numbers are valid.
"""

def display_menu():
    """Prints the main menu options."""
    print("\nContact Book Menu:")
    print("1. Add New Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")


def add_contact(contacts):
    """Prompts for a name and phone number, validates them, and adds to the dictionary."""
    name = input("Enter contact name: ").strip()
    if not name:
        print("Error: Contact name cannot be empty.")
        return

    # Check for duplicates (case-insensitive)
    for existing_name in contacts:
        if existing_name.lower() == name.lower():
            print(f"Contact '{existing_name}' already exists! Duplicate not added.")
            return

    phone = input("Enter phone number (digits only, 7-15 digits): ").strip()
    
    # Validate phone number
    if not phone.isdigit() or not (7 <= len(phone) <= 15):
        print("Error: Invalid phone number. Please enter 7 to 15 digits only.")
        return

    contacts[name] = phone
    print(f"Contact '{name}' added successfully!")


def view_contacts(contacts):
    """Displays all contacts sorted alphabetically by name."""
    if not contacts:
        print("The contact list is empty.")
        return

    print("\n--- All Contacts ---")
    # Extra credit enhancement: Sort contacts alphabetically
    for name in sorted(contacts.keys(), key=str.lower):
        print(f"Name: {name} | Phone: {contacts[name]}")
    print("--------------------")


def search_contact(contacts):
    """Searches for contacts using partial, case-insensitive name matching."""
    if not contacts:
        print("The contact list is empty.")
        return

    query = input("Enter name (or part of a name) to search: ").strip().lower()
    if not query:
        print("Error: Search query cannot be empty.")
        return

    matches = {name: phone for name, phone in contacts.items() if query in name.lower()}

    if matches:
        print("\n--- Search Results ---")
        for name, phone in sorted(matches.items(), key=lambda item: item[0].lower()):
            print(f"Name: {name} | Phone: {phone}")
        print("----------------------")
    else:
        print(f"No contacts found matching '{query}'.")


def delete_contact(contacts):
    """Deletes a contact by name (case-insensitive lookup)."""
    if not contacts:
        print("The contact list is empty.")
        return

    target = input("Enter the name of the contact to delete: ").strip()
    
    # Find the exact key matching the user's input
    matched_key = None
    for name in contacts:
        if name.lower() == target.lower():
            matched_key = name
            break

    if matched_key:
        del contacts[matched_key]
        print(f"Contact '{matched_key}' has been deleted.")
    else:
        print(f"Contact '{target}' not found.")


def main():
    """Main program loop handling user choices and exception catching."""
    contacts = {}

    while True:
        display_menu()
        try:
            choice = int(input("Enter your choice (1-5): "))
            
            if choice == 1:
                add_contact(contacts)
            elif choice == 2:
                view_contacts(contacts)
            elif choice == 3:
                search_contact(contacts)
            elif choice == 4:
                delete_contact(contacts)
            elif choice == 5:
                print("Exiting Contact Book. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 5.")
                
        except ValueError:
            print("Invalid input. Please enter a numeric choice (1-5).")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()

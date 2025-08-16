contacts = []

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email (optional): ")
    contact = {"name": name, "phone": phone, "email": email}
    contacts.append(contact)
    print("Contact added successfully!\n")

def view_contacts(): 
    if not contacts:
        print("No contacts found. \n")   
        return
    print("\n---Contact List --- \n")
    for i, contact in enumerate(contacts, start=1):
        print(f"{i}. Nmae: {contact['name']}, Phone: {contact['phone']}, Email: {contact['email']}")
    print()

def search_contact():
    name = input("Enter name to search: ").lower()    
    found = False
    for contact in contacts:
        if contact['name'].lower() == name:
            print(f"Found:Name: {contact['name']}, Phone: {contact['phone']}, Email: {contact['email']}\n")
            found = True
            break 
    if not found:
        print("Contact not found. \n")

def delete_contact():
    name = input("Enter name to delete: ").lower()
    global contacts
    contacts = [c for c in contacts if c['name'].lower() != name]
    print("Contact deleted if it existed. \n")

def main():
    while True:
        print("=== Contact Book ===")
        print("1. Add Contact")
        print("2. View Contacts") 
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == '1':
            add_contact()
        elif choice == '2':
            view_contacts()
        elif choice == '3':
            search_contact()
        elif choice == '4':
            delete_contact()
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid option, try again.\n")

if __name__ == "__main__":
    main()                                    

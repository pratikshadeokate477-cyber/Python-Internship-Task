
import json
import os

FILE_NAME = "contacts.json"


def load_contacts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []



def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)



def add_contact(contacts):
    print("\n--- ADD NEW CONTACT ---")

    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")
    address = input("Enter Address: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }

    contacts.append(contact)
    save_contacts(contacts)

    print("\nContact added successfully!")



def view_contacts(contacts):
    print("\n--- CONTACT LIST ---")

    if not contacts:
        print("No contacts found.")
        return

    for index, contact in enumerate(contacts, start=1):
        print(f"\nContact {index}")
        print("Name:", contact["name"])
        print("Phone:", contact["phone"])



def search_contact(contacts):
    print("\n--- SEARCH CONTACT ---")

    search = input("Enter Name or Phone Number: ").lower()

    found = False

    for contact in contacts:
        if (search in contact["name"].lower()
                or search in contact["phone"].lower()):

            print("\nContact Found!")
            print("Name:", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            print("Address:", contact["address"])

            found = True

    if not found:
        print("Contact not found.")



def update_contact(contacts):
    print("\n--- UPDATE CONTACT ---")

    phone = input("Enter phone number of contact to update: ")

    for contact in contacts:
        if contact["phone"] == phone:

            print("\nLeave a field empty to keep its old value.")

            name = input("Enter New Name: ")
            new_phone = input("Enter New Phone Number: ")
            email = input("Enter New Email: ")
            address = input("Enter New Address: ")

            if name:
                contact["name"] = name

            if new_phone:
                contact["phone"] = new_phone

            if email:
                contact["email"] = email

            if address:
                contact["address"] = address

            save_contacts(contacts)

            print("\nContact updated successfully!")
            return

    print("Contact not found.")



def delete_contact(contacts):
    print("\n--- DELETE CONTACT ---")

    phone = input("Enter phone number to delete: ")

    for contact in contacts:
        if contact["phone"] == phone:

            contacts.remove(contact)
            save_contacts(contacts)

            print("\nContact deleted successfully!")
            return

    print("Contact not found.")



def main():

    contacts = load_contacts()

    while True:

        print("\n================================")
        print("       CONTACT BOOK")
        print("================================")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")
        print("================================")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            add_contact(contacts)

        elif choice == "2":
            view_contacts(contacts)

        elif choice == "3":
            search_contact(contacts)

        elif choice == "4":
            update_contact(contacts)

        elif choice == "5":
            delete_contact(contacts)

        elif choice == "6":
            print("\nThank you for using Contact Book!")
            break

        else:
            print("\nInvalid choice! Please try again.")



if __name__ == "__main__":
    main()

import json

def load_data():
    try:
        with open("contact.txt" , "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    
def save_data(contacts):
    with open("contact.txt" , "w") as file:
        json.dump(contacts , file)
        
def add_contact(contacts):
    name = input("Enter your name: ")
    contact = input("Enter your phone no: ")
    email = input("Enter your email: ")

    contacts.append({"name" : name , "phone": contact , "email" : email})
    save_data(contacts)
    print("Contact added successfully") 

def search_contact(contacts):
    name = input("Enter the name of person you want to search: ")
    name = name.lower()
    found = False

    for contact in contacts:
        if contact["name"].lower() == name:
            print("Person's detail found...")
            print(f"Name: {contact['name']}")
            print(f"Phone: {contact['phone']}")
            print(f"Email: {contact['email']}")
            found = True
            break
        if not found:
            print("Contact not found")


def delete_contact(contacts):
    name = input("Enter the name of person you want to search: ")
    name = name.lower()
    index = 0
    found = False

    for i , contact in enumerate(contacts):
        if contact["name"].lower() == name:
            index = i
            found = True
            break

    if (found):
        del contacts[index]
        print("Contact deleted successfully")
        save_data(contacts)
    else:
        print("Contact not found")

def view_all_contacts(contacts):

    if not contacts:
        print("No contact found")
        return
    
    for contact in contacts:
        print(f"Name = {contact['name']} , Contact info = {contact['phone']} , Email = {contact['email']}")

def update_contact(contacts):

    print("What do you want to update-->\n1. Name\n2. Phone\n3. Email")
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid choice...Choose from 1,2,3")

    match choice:
        case 1:
            old_name = input("Enter your old name: ").lower()

def main():
    contacts = load_data()
    while True:
        print("\nContact Book")
        print("="*30)
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Delete contact")
        print("4. View all contacts")
        print("5. Update Contact Info")
        print("6. Exit Contact Book")
        print("="*30)

        try:
            choice = int(input("Enter  your choice: "))
        except ValueError:
            print("Please enter value between 1 to 5")

        match choice:
            case 1:
                add_contact(contacts)
            case 2:
                search_contact(contacts)
            case 3:
                delete_contact(contacts)
            case 4:
                view_all_contacts(contacts)
            case 5:
                update_contact(contacts)
            case 6:
                break
            case _:
                print("Invalid Choice.../// Enter Correct choice")

if __name__ == "__main__":
    main()

contacts = {}

while True:
    print()
    print("==========  Contact Menu ==========")
    print(" [1] Add Contact")
    print(" [2] View Contacts")
    print(" [3] Search Contact")
    print(" [4] Update Contact")
    print(" [5] Delete Contact")
    print(" [6] Exit")
    print()

    choice = input("Enter your choice: ")

    match choice:

        case "1":
            print()
            print("===== Add Contact =====")
            print()

            name = input("Enter name: ").strip().title()

            if name in contacts:
                print("Contact already exists")
            else:
                phone = input("Enter phone: ")
                email = input("Enter email: ")
                contacts[name] = {
                    "phone": phone,
                    "email" : email
                    }
                print()
                print(f"Contact '{name}' has been added.")
            

        case "2":
            print()
            print("===== View Contacts =====")
            print()

            if contacts == {}:
                print("No contacts saved yet.")
            else:
                for name, info in contacts.items():
                    print(f"Name: {name} | Phone:{info['phone']} | Email: {info['email']}")
        case "3":
            print()
            print("===== Search Contact =====")
            print()

            name = input("Enter name to search: ").strip().title()

            if name in contacts:
                print("===== Contact Information =====")
                print("Name: ", name)
                print("Phone: ", contacts[name]["phone"])
                print("Email: ", contacts[name]["email"])
            else:
                print("Not Found")

        case "4":
            print()
            print("===== Update Contact =====")
            print()

            name = input("Enter name to update: ").strip().title()
            
            if name in contacts:
                phone = input("Enter new phone number: ")
                email = input("Enter new email: ")

                contacts[name]["phone"] = phone
                contacts[name]["email"] = email

                print("Contact updated successfully.")
            else:
                print("Not found")
                
        case "5":
            print()
            print("===== Delete Contact =====")
            print()

            name = input("Enter a name to delete: ").strip().title()

            if name in contacts:
                contacts.pop(name)
                print("Contact deleted successfully")
            else:
                print("Not Found")
        case "6":
            print()
            print("===== Program Ended =====")
            print()
            break
        case _:
            print("Invalid choice")

            









        

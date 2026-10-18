contacts = [
        {"name":"Thabo", "phone":"0810000001", "email":"thabo@example.com"},
        {"name":"Zanele", "phone":"0820000002", "email":"zanele@example.com"},
        {"name":"Mpho", "phone":"0830000003", "email":"mpho@example.com"},
    ]

user_input= int(input("1=Add, 2=Search, 3=Delete, 4=View All, 5=Exit: "))

while user_input < 6 and user_input > 0:
    if user_input == 1:
        def add_contact():
            new_name = input("Please add a new contact name: ")
            new_phone = input("Please add a new contact phone: ")
            new_email = input("Please add a new contact email: ")

            contacts.append({"name":new_name, "phone":new_phone, "email":new_email})

            print(contacts)

        add_contact()

    elif user_input == 2:
        def search_contact(name):
            for i in range(0, len(contacts)):
                if contacts[i]["name"] == name:
                    return contacts[i]
            return None

        search_name = input("Enter a name: ")
        contact = search_contact(search_name)
        print(contact)

    elif user_input == 3:
        def delete_contact(name):
            for i in range(0, len(contacts)):
                if contacts[i]["name"] == name:
                    del contacts[i]
                    return contacts

        delete_name = input("Enter a name: ")
        contact = delete_contact(delete_name)
        print(contact)

    elif user_input == 4:
        def view_all():
            if len(contacts) == 0:
                print("No contacts found.")
                return

            print("\n----- Contact List -----")

            for i in range(len(contacts)):
                print(f"\nContact {i + 1}")
                print(f"Name: {contacts[i]['name']}")
                print(f"Phone: {contacts[i]['phone']}")
                print(f"Email: {contacts[i]['email']}")
                print("------------------------")

        view_all()

    else:
        break

    user_input = int(input("1=Add, 2=Search, 3=Delete, 4=View All, 5=Exit: "))

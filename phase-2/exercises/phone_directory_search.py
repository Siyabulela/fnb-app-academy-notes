contacts = {
    "Mark": "07487652",
    "John": "0836985471",
    "Leah": "0851568789",
}

name = input("Enter the name of the person you want to search: ")

if name in contacts:
    print(f"Found! {name}'s number is {contacts[name]}")
else:
    print("Contact not found.")

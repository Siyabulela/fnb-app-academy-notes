# Creating a professional system email generator

fname = str(input("Enter your first name: ").strip())
sname = str(input("Enter your last name: ").strip())

username = f"{fname[0]}{sname}"

print(f"Your email is: {username.lower()}@flowsa.com")
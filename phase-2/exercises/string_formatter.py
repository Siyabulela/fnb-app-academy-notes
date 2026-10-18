fname = str(input("Enter your first name: ").strip())
sname = str(input("Enter your last name: ").strip())
bio = str(input("Add a short bio: ").strip())

username = f"{fname[0]}{sname}"
fullName = f"{fname} {sname}"
bioLength = len(bio)
bio = bio.replace("I am", "I'm")

print("-----------------------------------")
print(f"Username: {username.lower()}\nFull name: {fullName.title()}\nBio: {bio}\nLength of your bio: {bioLength}\n")
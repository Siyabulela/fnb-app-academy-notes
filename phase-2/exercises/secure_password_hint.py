password = str(input("Please enter your secure password: ")).strip()

print(f"Your password hint: It starts with {password[0].upper()} and ends with {password[-1].upper()}")

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

print(f"------------------")
print(f"Using +: {num1 + num2}")
print(f"Using -: {num1 - num2}")
print(f"Using *: {num1 * num2}")

if num2 == 0 or num1 == 0:
    print("Using / : Cannot divide by zero.")
    print("Using //: Cannot divide by zero.")
    print("Using % : Cannot divide by zero.")
else:
    print(f"Using /: {num1 / num2}")
    print(f"Using //: {num1 // num2}")
    print(f"Using %: {num1 % num2}")
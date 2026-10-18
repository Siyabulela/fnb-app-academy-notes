# Defining the simple function
def greet_user():
    print("Welcome to the application")

# Calling the fuction (Running)
# greet_user()

# --------------------------------------------

# Define a fuction with a parameter
def tax_calculator(amount):
    tax = amount * 0.15
    print(f"The vat fpr the amount R{amount} is R{round(tax, 2)}")

# tax_calculator(100);
# tax_calculator(540);

# --------------------------------------------
# function that calculate numbers
def number_calculator(num1, num2):
    answer = num1 + num2
    return answer



print(number_calculator(233, 56))
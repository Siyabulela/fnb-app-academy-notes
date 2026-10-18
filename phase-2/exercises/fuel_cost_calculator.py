kms = float(input("How many kilometers do you want to drive? "))
petrol_price = float(input("How much is the price of petrol currently? "))

liters_needed = kms / 10
total_cost = liters_needed * petrol_price

print("----------------------------------")
print(f"The price you must pay is R{round(total_cost, 2)}")
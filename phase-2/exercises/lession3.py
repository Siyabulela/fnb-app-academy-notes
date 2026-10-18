# Calculating the tip 

bill = float(input("Please enter the bill amount: R"))
vat = 0.15 

val_vat = bill * vat
total_cost = val_vat + bill

print(f"-------------------------------")
print(f"Here is the tax amount: R{round(val_vat, 2)}")
print(f"Here is the total cost: R{round(total_cost, 2)}")

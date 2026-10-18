withdrawal = float(input("How much would you like to withdraw? "))

balance = 500

if withdrawal < 1:
    print("Invalid amount”. You must withdraw more than “R0”.")
elif withdrawal <= balance:
    balance = balance - withdrawal
    print(f"Withdrawal successful! Remaining balance: R{balance}")
else:
    print("Declined. Insufficient funds")
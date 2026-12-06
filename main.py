# Mobile Money
# Transfer Money

while True:
    amount = float(input("Enter the amount to transfer: GH₵ "))

    if amount <= 0:
        print("Invalid amount.")
        continue
    else:
        break

network = input("Enter your network (MTN, Telecel, AirtelTigo):").strip().lower()
while True:
    if network != "mtn" and network != "telecel" and network != "airteltigo":
        print("Invalid network. Please enter a valid network.")
        network = input("Enter your network (MTN, Telecel, AirtelTigo):").strip().lower()
    else:
        break

while True:
    number = int(input("Enter the recipient's mobile number: "))
    confirm_number = int(input("Enter recipient's number again: "))

    if number != confirm_number:
        print("The numbers do not match. Please try again.")
        continue
    else:
        break

confirmation = input("Do you want to confirm transfer? (yes/no): ").strip().lower()
if confirmation == "yes":
    print("Transfer confirmed. congratulations on successfully transferring GH₵", amount, "to", number)
elif confirmation == "no":
    print("Transfer cancelled.error: Transfer not confirmed.")

if amount <= 100 and network == "MTN" or network == "Telecel":
    base_fee = amount * 0.03
elif amount <= 1000 and network == "MTN" or network == "Telecel":
    base_fee = amount * 0.05
else:    
    base_fee = amount * 0.02


if amount <= 100 and network == "AirtelTigo":
    base_fee = amount * 0.02
elif amount <= 1000 and network == "AirtelTigo":
    base_fee = amount * 0.04
else:
    base_fee = amount * 0.01
print(f"Transfer fee: GH₵ {base_fee:.2f}")



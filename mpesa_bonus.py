message = input("Paste your M-Pesa confirmation message: ")

parts = message.split()

print(parts)

transaction_code = parts[0]

print("Transaction code:", transaction_code)

amount_text = parts[2].replace("Ksh", "").replace(",", "")

amount = float(amount_text)

print("Amount sent: KES", amount)

recipient = parts[5] + " " + parts[6]

recipient_name = recipient.title()

print("Sent to:", recipient_name)

balance_text = parts[17].replace("Ksh", "").replace(",", "").rstrip(".")

balance = float(balance_text)

print("New balance: KES", balance)
cost_text = parts[20].replace("Ksh", "").rstrip(".")

cost = float(cost_text)

print("Transaction cost: KES", cost)

balance_before = balance + amount + cost

print("Balance before transaction: KES", balance_before)

cost_percentage = (cost / amount) * 100

print("Transaction cost percentage:", round(cost_percentage, 2), "%")

print("\n--- M-PESA TRANSACTION SUMMARY ---")

print(f"Transaction Code: {transaction_code}")
print(f"Sent to: {recipient_name}")
print(f"Amount: KES {amount:,.2f}")
print(f"Cost: KES {cost:,.2f} ({cost_percentage:.2f}%)")
print(f"Balance before: KES {balance_before:,.2f}")
print(f"Balance after: KES {balance:,.2f}")
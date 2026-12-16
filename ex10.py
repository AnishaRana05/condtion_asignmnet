balance = float(input("Enter balance: "))
price = float(input("Enter package price: "))

if balance >= price:
    remaining = balance - price
    print(f"Package activated, remaining balance: {remaining}")
else:
    needed = price - balance
    print(f"Insufficient balance, need Rs {needed} more")
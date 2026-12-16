bill = float(input("Enter bill amount (Rs): "))

if bill >= 5000:
    discount = bill * 0.10
elif bill >= 2000:
    discount = bill * 0.05
else:
    discount = 0.0

final_pay = bill - discount
print(f"Discount: {discount}, Pay: {final_pay}")

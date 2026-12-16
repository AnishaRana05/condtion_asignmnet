matric = float(input("Enter Matric (%): "))
inter = float(input("Enter Inter (%): "))
entry_test = float(input("Enter Entry test score: "))

if (matric >= 60 and inter >= 50) or entry_test >= 70:
    print("Eligible")
else:
    print("Not eligible")

# Progressive Electricity Billing

months = []
units_list = []
bills = []

n = int(input("Enter number of months: "))

for i in range(n):

    month = input("\nEnter month name: ")
    units = float(input("Enter electricity units consumed: "))

    # Calculate electricity charges
    if units <= 100:
        energy_charge = units * 1.5

    elif units <= 200:
        energy_charge = (100 * 1.5) + ((units - 100) * 2.5)

    else:
        energy_charge = (100 * 1.5) + (100 * 2.5) + ((units - 200) * 4)

    fixed_charge = 50

    # Calculate surcharge
    if units > 200:
        surcharge = energy_charge * 0.05
    else:
        surcharge = 0

    # Calculate rebate
    if units <= 100:
        rebate = energy_charge * 0.05
    else:
        rebate = 0

    total_bill = energy_charge + fixed_charge + surcharge - rebate

    months.append(month)
    units_list.append(units)
    bills.append(total_bill)

    print("\nElectricity Bill")
    print("Month:", month)
    print("Units Consumed:", units)
    print("Energy Charge:", energy_charge)
    print("Fixed Charge:", fixed_charge)
    print("Surcharge:", surcharge)
    print("Rebate:", rebate)
    print("Total Bill: Rs.", round(total_bill, 2))


# Compare monthly bills

print("\n===== MONTHLY BILL COMPARISON =====")

for i in range(n):
    print(months[i], ":", round(bills[i], 2))

# Identify unusual increases

for i in range(1, n):

    increase = bills[i] - bills[i - 1]

    if bills[i - 1] > 0:
        percentage = (increase / bills[i - 1]) * 100

        if percentage > 20:
            print("\nUnusual increase detected in", months[i])
            print("Bill increased by:", round(percentage, 2), "%")

        else:
            print("\nNo unusual increase in", months[i])

print("\nElectricity Billing Analysis Completed")

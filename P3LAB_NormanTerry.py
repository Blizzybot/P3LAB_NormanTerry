# ===============================================================================
# Name: Terry Norman
# Course: CTI-100
# Assignment: P3LAB
# This program calculates the the amount of Dollars, Quarters, Dimes, Nickels, and Pennies needed to to make a payment.
# ===============================================================================
print()
# Get user input
amount = float(input("Enter the amount of money as a float: $"))
print()
# Convert to cents (to avoid floating point issues)
cents = int(round(amount * 100))
print()
#Check for zero or negative input
if cents <= 0:
    print("No change needed.")
else:
    # Calculate the number of each coin
    dollars = cents // 100
    cents %= 100

    quarters = cents // 25
    cents %= 25

    dimes = cents // 10
    cents %= 10

    nickels = cents // 5
    cents %= 5

    pennies = cents

    # Display the results
    print(f"Dollars: {dollars}")
    print(f"Quarters: {quarters}")
    print(f"Dimes: {dimes}")
    print(f"Nickels: {nickels}")
    print(f"Pennies: {pennies}")
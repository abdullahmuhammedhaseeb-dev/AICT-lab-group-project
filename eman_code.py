def calculate_bill(units):
    if units <= 100:
        rate = 10
    elif units <= 200:
        rate = 15
    elif units <= 300:
        rate = 20
    else:
        rate = 25

    electricity_charges = units * rate
    return electricity_charges, rate

units = int(input("Enter units consumed: "))
charges, rate = calculate_bill(units)
print("Rate per unit:", rate)
print("Electricity charges:", charges)
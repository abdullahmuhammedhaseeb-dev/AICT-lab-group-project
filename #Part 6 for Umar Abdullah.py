#Part 6 for Umar Abdullah

units = get_units()

charges, rate = calculate_bill(units)

tax, rent, fixed, total = additional_charges(charges)

display_bill(name, meter_no, units, rate,
             charges, tax, rent, fixed, total)

print("\nThank you for using our calculator!")
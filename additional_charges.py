
# Additional Charges and Tax

def additional_charges(charges):
    tax = charges * 0.10
    meter_rent = 100
    fixed_charges = 150

    total = charges + tax + meter_rent + fixed_charges

    return tax, meter_rent, fixed_charges, total
if __name__ == "__main__":
    print(additional_charges(1000))
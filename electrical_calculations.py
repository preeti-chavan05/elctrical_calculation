# Function 1: Ohm's Law
# Formula: Resistance = Voltage / Current

def ohms_law(v, i):

    if v < 0:
        raise ValueError("Voltage cannot be negative")

    if i <= 0:
        raise ValueError("Current must be greater than zero")

    return v / i


# Function 2: Convert kW to HP

def kw_to_hp(kw):

    if kw < 0:
        raise ValueError("Power cannot be negative")

    return kw * 1.34102


# Function 3: Electricity Bill Calculator

def slab_rate(units):

    if units < 0:
        raise ValueError("Units cannot be negative")

    if units <= 100:
        return units * 1.50

    elif units <= 200:
        return (100 * 1.50) + ((units - 100) * 2.50)

    else:
        return (100 * 1.50) + (100 * 2.50) + ((units - 200) * 4)


# Test the functions manually

if __name__ == "__main__":

    print("Resistance:", ohms_law(12, 2), "Ohms")
    print("Power:", kw_to_hp(1), "HP")
    print("Electricity Bill: Rs.", slab_rate(250))

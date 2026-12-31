appliances = {}


def add_appliance(name, power):
    """Add an appliance with its rated power in watts."""

    if name in appliances:
        return "Duplicate appliance"

    if not isinstance(power, (int, float)) or isinstance(power, bool) or power < 0:
        return "Invalid power rating"

    appliances[name] = power
    return "Appliance added successfully"


def remove_appliance(name):
    """Remove an appliance."""

    if name in appliances:
        del appliances[name]
        return "Appliance removed successfully"

    return "Appliance not found"


def search_appliance(name):
    """Search for an appliance."""

    return appliances.get(name, "Appliance not found")


def total_load():
    """Calculate total connected load."""

    return sum(appliances.values())


def max_consumer():
    """Find the appliance with maximum power consumption."""

    if not appliances:
        return None

    return max(appliances, key=appliances.get)


if __name__ == "__main__":

    add_appliance("Fan", 75)
    add_appliance("LED", 20)
    add_appliance("Refrigerator", 250)
    add_appliance("AC", 1500)

    print("Appliances:", appliances)
    print("Total connected load:", total_load(), "W")
    print("Maximum consumer:", max_consumer())
    print("Fan rating:", search_appliance("Fan"))

    remove_appliance("LED")
    print("After removal:", appliances)

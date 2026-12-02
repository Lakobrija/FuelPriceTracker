def find_changes(old, new, countries=None, fuels=("b95", "b98", "diesel")):
    changes = []
    for country, data in new.items():
        if countries and country not in countries:
            continue
        for fuel in fuels:
            old_price = old.get((country, fuel))
            new_price = data[fuel]
            if old_price is not None and old_price != new_price:
                changes.append((country, fuel, old_price, new_price))
    return changes

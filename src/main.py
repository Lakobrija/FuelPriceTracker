from storage import init_db, save_all_prices, get_all_prices
from scraper import fetch_prices

def find_changes(old, new):
    changes = []
    for country, data in new.items():
        for fuel in ("b95", "b98", "diesel"):
            old_price = old[(country, fuel)]
            new_price = data[fuel]
            if old_price is not None and old_price != new_price:
                changes.append((country, fuel, old_price, new_price))
    return changes

def main():
    init_db()
    old = get_all_prices()
    new = fetch_prices()

    changes = find_changes(old, new)
    save_all_prices(new)

    if not changes:
        print("Ni sprememb v cenah")

    for country, fuel, old_price, new_price in changes:
        print(f"{country}, {fuel}: {old_price} --> {new_price}")

if __name__ == "__main__":
    main()

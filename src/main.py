from scraper import fetch_prices
from storage import init_db, save_all_prices, get_all_prices
from notifier import send_email, format_changes

FUELS = ("b95", "b98", "diesel")

def find_changes(old, new, countries=None, fuels=FUELS):
    changes = []
    for country, data in new.items():
        if countries and country not in countries:
            continue
        for fuel in fuels:
            old_price = old[(country, fuel)]
            new_price = data[fuel]
            if old_price is not None and old_price != new_price:
                changes.append((country, fuel, old_price, new_price))
    return changes

def main():
    init_db()
    old = get_all_prices()
    new = fetch_prices()

    changes = find_changes(old, new, "Slovenija")
    save_all_prices(new)

    if not changes:
        send_email("Spremembe cen goriv", "Ni sprememb v cenah")
    else:
        send_email("Spremembe cen goriv", format_changes(changes))

if __name__ == "__main__":
    main()

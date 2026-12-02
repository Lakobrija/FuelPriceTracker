from scraper import fetch_prices
from storage import init_db, save_all_prices, get_all_prices
from notifier import send_email, format_changes
from pathlib import Path

import yaml

FUELS = ("b95", "b98", "diesel")
CONFIG_PATH = Path(__file__).resolve().parent.parent / "config.yaml"

def load_config():
    with open(CONFIG_PATH, encoding="utf-8") as f:
        return yaml.safe_load(f)

def find_changes(old, new, countries=None, fuels=FUELS):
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

def main():
    init_db()
    old = get_all_prices()
    new = fetch_prices()
    config = load_config()

    changes = find_changes(
        old, new,
        countries=config["countries"],
        fuels=config["fuels"]
    )

    if changes:
        send_email("Spremembe cen goriv", format_changes(changes))

    save_all_prices(new)

if __name__ == "__main__":
    main()

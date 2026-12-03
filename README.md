# FuelPriceTracker

Python script that reads fuel prices for European countries from AMZS and sends an email when the price of a selected fuel in a selected country changes.

Data source: [AMZS](https://www.amzs.si/na-poti/cene-goriv-po-evropi). Prices are informative only. This is a personal project and the scraped data is not stored in or published through this repository.

## Setup

```bash
python -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
cp config.example.yaml config.yaml
cp .env.example .env
```

Edit `config.yaml` (countries and fuels to track, names as written on AMZS, e.g. `Hrvaška`) and `.env` (Gmail address and an [app password](https://myaccount.google.com/apppasswords)).

## Run

```bash
.venv/bin/python src/main.py
```

The first run only stores the current prices. Later runs send an email when a tracked price changes.

Example cron entry (daily at 7:00):

```
0 7 * * * cd /path/to/FuelPriceChecker && .venv/bin/python src/main.py >> cron.log 2>&1
```

## Tests

```bash
pip install -r requirements-dev.txt
pytest
```

## Tech

Python, requests, BeautifulSoup, SQLite, smtplib, PyYAML, pytest

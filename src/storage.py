import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "prices.db"

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS prices (
                country TEXT NOT NULL,
                fuel TEXT NOT NULL,
                price TEXT,
                PRIMARY KEY (country, fuel)
            )
        """)
        conn.commit()

def save_all_prices(prices):
    rows = [
        (country, fuel, None if data[fuel] == "/" else data[fuel])
        for country, data in prices.items()
        for fuel in ("b95", "b98", "diesel")
    ]
    with sqlite3.connect(DB_PATH) as conn:
        conn.executemany("""
            INSERT INTO prices (country, fuel, price) VALUES (?, ?, ?)
            ON CONFLICT(country, fuel) DO UPDATE SET price = excluded.price       
        """, rows)
        conn.commit()

def get_all_prices():
    with sqlite3.connect(DB_PATH) as conn:
        rows = conn.execute("""
            SELECT *
            FROM prices
        """).fetchall()
    return {(country, fuel): price for country, fuel, price in rows}

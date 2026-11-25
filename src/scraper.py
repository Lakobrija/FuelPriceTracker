from bs4 import BeautifulSoup
import requests

URL = "https://www.amzs.si/na-poti/cene-goriv-po-evropi"
headers = {"User-Agent": "Mozilla/5.0"}

def fetch_prices():
    response = requests.get(URL, headers=headers)
    response.raise_for_status()
    soup = BeautifulSoup(response.content, "html.parser")

    table = soup.find("table")
    if table is None:
        raise ValueError("Tabela s cenami ni najdena")

    prices = {}
    for tr in table.find_all("tr"):
        td = tr.find_all("td")
        if len(td) > 0:
            country = td[0].get_text()
            prices[country] = {
                "b95": " ".join(td[1].get_text().split()[:2]) or "/",
                "b98": " ".join(td[2].get_text().split()[:2]) or "/",
                "diesel": " ".join(td[3].get_text().split()[:2]) or "/",
                "last_change": td[4].get_text() or "/",
            }
    return prices

if __name__ == "__main__":
    try:
        print(fetch_prices())
    except Exception as e:
        print(f"Napaka: {e}")

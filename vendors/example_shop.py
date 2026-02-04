import requests
from bs4 import BeautifulSoup
from base import VendorBase

class ExampleShop(VendorBase):
    name = "ExampleShop"

    def get_price(self, url: str):
        headers = {"User-Agent": "Mozilla/5.0"}
        r = requests.get(url, headers=headers, timeout=15)
        r.raise_for_status()

        soup = BeautifulSoup(r.text, "html.parser")

        price_text = soup.select_one(".price").text.strip()
        price = float(price_text.replace("€", "").replace("," "."))
        return price, "EUR"
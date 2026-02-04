from database import SessionLocal
from models import ProductVendorLink, Price
from vendors import VENDOR_REGISTRY


def fetch_all_prices():
    session = SessionLocal()

    links = session.query(ProductVendorLink).all()

    for link in links:
        vendor_name = link.vendor.name
        url = link.product_url

        print(f"Hole Preis für {link.product.name} bei {vendor_name}")

        vendor_class = VENDOR_REGISTRY.get(vendor_name)

        if not vendor_class:
            print(f"⚠ Kein Scraper für Vendor '{vendor_name}' gefunden")
            continue

        vendor = vendor_class()

        try:
            price_value, currency = vendor.get_price(url)

            price = Price(
                product_vendor_id=link.id,
                price=price_value,
                currency=currency
            )

            session.add(price)
            session.commit()

            print(f"✅ {price_value} {currency} gespeichert")

        except Exception as e:
            print(f"❌ Fehler bei {vendor_name}: {e}")

    session.close()


if __name__ == "__main__":
    fetch_all_prices()
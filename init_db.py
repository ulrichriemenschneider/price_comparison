from database import init_db, SessionLocal
from models import Product, Vendor, ProductVendorLink

def seed_data():
    session = SessionLocal()

    # Beispiel-Produkt
    product = Product(name="Beispiel Artikel", description="Nur zum Testen")

    # Beispiel-Anbieter
    vendor = Vendor(name="ExampleShop", base_url="https://example.com")

    session.add_all([product, vendor])
    session.commit()

    # Verknüpfung Produkt ↔ Anbieter mit URL
    link = ProductVendorLink(
        product_id=product.id,
        vendor_id=vendor.id,
        product_url="https://example.com/product/123"
    )

    session.add(link)
    session.commit()
    session.close()


if __name__ == "__main__":
    init_db()
    seed_data()
    print("Datenbank und Beispiel-Daten erstellt.")
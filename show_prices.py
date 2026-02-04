import csv
import matplotlib.pyplot as plt
from sqlalchemy import func
from database import SessionLocal
from models import Product, ProductVendorLink, Price


# -------------------------------------------------
# LETZTE PREISE
# -------------------------------------------------

def show_latest_prices(session, product_filter=None):
    print("\n=== Letzte gespeicherte Preise ===\n")

    subquery = (
        session.query(
            Price.product_vendor_id,
            func.max(Price.timestamp).label("max_time")
        )
        .group_by(Price.product_vendor_id)
        .subquery()
    )

    query = (
        session.query(ProductVendorLink, Price)
        .join(subquery, ProductVendorLink.id == subquery.c.product_vendor_id)
        .join(
            Price,
            (Price.product_vendor_id == subquery.c.product_vendor_id) &
            (Price.timestamp == subquery.c.max_time)
        )
        .join(Product)
    )

    if product_filter:
        query = query.filter(Product.name.ilike(f"%{product_filter}%"))

    results = query.all()

    if not results:
        print("Keine Preise gefunden.")
        return

    for link, price in results:
        print(f"{link.product.name} @ {link.vendor.name}")
        print(f"   {price.price:.2f} {price.currency}")
        print(f"   zuletzt aktualisiert: {price.timestamp}")
        print("-" * 40)


# -------------------------------------------------
# PREISVERLAUF (TEXT)
# -------------------------------------------------

def show_price_history(session):
    products = session.query(Product).order_by(Product.name).all()
    print("\nProdukt auswählen:")
    for p in products:
        print(f"{p.id}: {p.name}")

    pid = input("Produkt-ID: ")
    if not pid.isdigit():
        return

    pid = int(pid)

    links = session.query(ProductVendorLink).filter_by(product_id=pid).all()
    if not links:
        print("Keine Anbieter für dieses Produkt hinterlegt.")
        return

    print("\n=== Preisverlauf ===\n")

    for link in links:
        print(f"\n{link.product.name} @ {link.vendor.name}")
        prices = (
            session.query(Price)
            .filter_by(product_vendor_id=link.id)
            .order_by(Price.timestamp)
            .all()
        )

        if not prices:
            print("   Keine Preisdaten.")
            continue

        for p in prices:
            print(f"   {p.timestamp} → {p.price:.2f} {p.currency}")


# -------------------------------------------------
# PREISDIAGRAMM ALS PNG
# -------------------------------------------------

def plot_price_history(session):
    products = session.query(Product).order_by(Product.name).all()
    print("\nProdukt auswählen:")
    for p in products:
        print(f"{p.id}: {p.name}")

    pid = input("Produkt-ID: ")
    if not pid.isdigit():
        return

    pid = int(pid)
    product = session.get(Product, pid)
    if not product:
        return

    links = session.query(ProductVendorLink).filter_by(product_id=pid).all()
    if not links:
        print("Keine Anbieter für dieses Produkt.")
        return

    plt.figure()
    has_data = False

    for link in links:
        prices = (
            session.query(Price)
            .filter_by(product_vendor_id=link.id)
            .order_by(Price.timestamp)
            .all()
        )

        if not prices:
            continue

        has_data = True
        times = [p.timestamp for p in prices]
        values = [p.price for p in prices]

        plt.plot(times, values, marker="o", label=link.vendor.name)

    if not has_data:
        print("Keine Preisdaten zum Plotten vorhanden.")
        return

    plt.title(f"Preisentwicklung: {product.name}")
    plt.xlabel("Zeit")
    plt.ylabel("Preis")
    plt.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()

    filename = f"price_history_product_{pid}.png"
    plt.savefig(filename)
    plt.close()

    print(f"📈 Diagramm gespeichert als {filename}")


# -------------------------------------------------
# CSV EXPORT
# -------------------------------------------------

def export_prices_to_csv(session):
    filename = "price_export.csv"

    rows = (
        session.query(
            Product.name,
            ProductVendorLink.product_url,
            Price.price,
            Price.currency,
            Price.timestamp
        )
        .join(ProductVendorLink, Product.id == ProductVendorLink.product_id)
        .join(Price, ProductVendorLink.id == Price.product_vendor_id)
        .order_by(Product.name, Price.timestamp)
        .all()
    )

    if not rows:
        print("Keine Daten zum Exportieren.")
        return

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Produkt", "URL", "Preis", "Währung", "Zeitpunkt"])
        writer.writerows(rows)

    print(f"✅ Exportiert nach {filename}")


# -------------------------------------------------
# MENÜ
# -------------------------------------------------

def main():
    session = SessionLocal()

    while True:
        print("\n====== PREIS-AUSWERTUNG ======")
        print("1 - Letzte Preise anzeigen")
        print("2 - Letzte Preise für bestimmtes Produkt")
        print("3 - Preisverlauf eines Produkts (Text)")
        print("4 - Preisdiagramm als PNG erzeugen")
        print("5 - Alle Preise als CSV exportieren")
        print("0 - Beenden")

        choice = input("> ")

        if choice == "1":
            show_latest_prices(session)
        elif choice == "2":
            name = input("Produktname (Teil reicht): ")
            show_latest_prices(session, product_filter=name)
        elif choice == "3":
            show_price_history(session)
        elif choice == "4":
            plot_price_history(session)
        elif choice == "5":
            export_prices_to_csv(session)
        elif choice == "0":
            break

    session.close()
    print("Fertig 👋")


if __name__ == "__main__":
    main()
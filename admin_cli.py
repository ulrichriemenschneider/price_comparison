from database import SessionLocal
from models import Product, Vendor, ProductVendorLink


# ---------- Hilfsfunktionen ----------

def input_int(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        print("Bitte eine gültige Zahl eingeben.")
        return None


def pause():
    input("\nEnter drücken zum Fortfahren...")


# =========================================================
# VENDOR CRUD
# =========================================================

def list_vendors(session):
    vendors = session.query(Vendor).order_by(Vendor.id).all()
    print("\n--- Anbieter ---")
    for v in vendors:
        print(f"{v.id}: {v.name} ({v.base_url or 'keine URL'})")


def create_vendor(session):
    name = input("Name des Anbieters: ").strip()
    base_url = input("Base URL (optional): ").strip()

    vendor = Vendor(name=name, base_url=base_url or None)
    session.add(vendor)
    session.commit()
    print("✅ Anbieter erstellt.")


def update_vendor(session):
    list_vendors(session)
    vid = input_int("ID des Anbieters zum Bearbeiten: ")
    if not vid:
        return

    vendor = session.get(Vendor, vid)
    if not vendor:
        print("Anbieter nicht gefunden.")
        return

    vendor.name = input(f"Neuer Name ({vendor.name}): ") or vendor.name
    vendor.base_url = input(f"Neue Base URL ({vendor.base_url}): ") or vendor.base_url

    session.commit()
    print("✏️ Anbieter aktualisiert.")


def delete_vendor(session):
    list_vendors(session)
    vid = input_int("ID des Anbieters zum Löschen: ")
    if not vid:
        return

    vendor = session.get(Vendor, vid)
    if not vendor:
        print("Anbieter nicht gefunden.")
        return

    session.delete(vendor)
    session.commit()
    print("🗑 Anbieter gelöscht.")


def vendor_menu(session):
    while True:
        print("\n=== Anbieter-Menü ===")
        print("1 - Anzeigen")
        print("2 - Neu anlegen")
        print("3 - Bearbeiten")
        print("4 - Löschen")
        print("0 - Zurück")

        choice = input("> ")

        if choice == "1":
            list_vendors(session)
            pause()
        elif choice == "2":
            create_vendor(session)
            pause()
        elif choice == "3":
            update_vendor(session)
            pause()
        elif choice == "4":
            delete_vendor(session)
            pause()
        elif choice == "0":
            break


# =========================================================
# PRODUCT CRUD
# =========================================================

def list_products(session):
    products = session.query(Product).order_by(Product.id).all()
    print("\n--- Artikel ---")
    for p in products:
        print(f"{p.id}: {p.name} ({p.description or 'keine Beschreibung'})")


def create_product(session):
    name = input("Produktname: ").strip()
    desc = input("Beschreibung (optional): ").strip()

    product = Product(name=name, description=desc or None)
    session.add(product)
    session.commit()
    print("✅ Produkt erstellt.")


def update_product(session):
    list_products(session)
    pid = input_int("ID des Produkts zum Bearbeiten: ")
    if not pid:
        return

    product = session.get(Product, pid)
    if not product:
        print("Produkt nicht gefunden.")
        return

    product.name = input(f"Neuer Name ({product.name}): ") or product.name
    product.description = input(f"Neue Beschreibung ({product.description}): ") or product.description

    session.commit()
    print("✏️ Produkt aktualisiert.")


def delete_product(session):
    list_products(session)
    pid = input_int("ID des Produkts zum Löschen: ")
    if not pid:
        return

    product = session.get(Product, pid)
    if not product:
        print("Produkt nicht gefunden.")
        return

    session.delete(product)
    session.commit()
    print("🗑 Produkt gelöscht.")


def product_menu(session):
    while True:
        print("\n=== Produkt-Menü ===")
        print("1 - Anzeigen")
        print("2 - Neu anlegen")
        print("3 - Bearbeiten")
        print("4 - Löschen")
        print("0 - Zurück")

        choice = input("> ")

        if choice == "1":
            list_products(session)
            pause()
        elif choice == "2":
            create_product(session)
            pause()
        elif choice == "3":
            update_product(session)
            pause()
        elif choice == "4":
            delete_product(session)
            pause()
        elif choice == "0":
            break


# =========================================================
# PRODUCT ↔ VENDOR LINKS
# =========================================================

def list_links(session):
    links = session.query(ProductVendorLink).all()
    print("\n--- Produkt ↔ Anbieter Verknüpfungen ---")
    for l in links:
        print(f"{l.id}: {l.product.name} @ {l.vendor.name}")
        print(f"    URL: {l.product_url}")


def create_link(session):
    print("\nProdukt auswählen:")
    products = session.query(Product).all()
    for p in products:
        print(f"{p.id}: {p.name}")

    product_id = input_int("Produkt-ID: ")
    product = session.get(Product, product_id)
    if not product:
        print("Ungültiges Produkt.")
        return

    print("\nAnbieter auswählen:")
    vendors = session.query(Vendor).all()
    for v in vendors:
        print(f"{v.id}: {v.name}")

    vendor_id = input_int("Anbieter-ID: ")
    vendor = session.get(Vendor, vendor_id)
    if not vendor:
        print("Ungültiger Anbieter.")
        return

    url = input("Produkt-URL beim Anbieter: ").strip()

    link = ProductVendorLink(
        product_id=product.id,
        vendor_id=vendor.id,
        product_url=url
    )

    session.add(link)
    session.commit()
    print("✅ Verknüpfung erstellt.")


def update_link(session):
    list_links(session)
    lid = input_int("ID der Verknüpfung zum Bearbeiten: ")
    if not lid:
        return

    link = session.get(ProductVendorLink, lid)
    if not link:
        print("Nicht gefunden.")
        return

    new_url = input(f"Neue URL ({link.product_url}): ").strip()
    if new_url:
        link.product_url = new_url
        session.commit()
        print("✏️ URL aktualisiert.")


def delete_link(session):
    list_links(session)
    lid = input_int("ID der Verknüpfung zum Löschen: ")
    if not lid:
        return

    link = session.get(ProductVendorLink, lid)
    if not link:
        print("Nicht gefunden.")
        return

    session.delete(link)
    session.commit()
    print("🗑 Verknüpfung gelöscht.")


def link_menu(session):
    while True:
        print("\n=== Produkt-Anbieter-Verknüpfungen ===")
        print("1 - Anzeigen")
        print("2 - Neu anlegen")
        print("3 - URL bearbeiten")
        print("4 - Löschen")
        print("0 - Zurück")

        choice = input("> ")

        if choice == "1":
            list_links(session)
            pause()
        elif choice == "2":
            create_link(session)
            pause()
        elif choice == "3":
            update_link(session)
            pause()
        elif choice == "4":
            delete_link(session)
            pause()
        elif choice == "0":
            break


# =========================================================
# MAIN MENU
# =========================================================

def main():
    session = SessionLocal()

    while True:
        print("\n====== ADMIN TOOL ======")
        print("1 - Anbieter verwalten")
        print("2 - Artikel verwalten")
        print("3 - Produkt einem Anbieter zuordnen")
        print("0 - Beenden")

        choice = input("> ")

        if choice == "1":
            vendor_menu(session)
        elif choice == "2":
            product_menu(session)
        elif choice == "3":
            link_menu(session)
        elif choice == "0":
            break

    session.close()
    print("Bye 👋")


if __name__ == "__main__":
    main()
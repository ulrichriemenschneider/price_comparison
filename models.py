from datetime import datetime
from sqlalchemy import (
    Column, Integer, String, Float, DateTime, ForeignKey, UniqueConstraint
)
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    description = Column(String)

    vendor_links = relationship("ProductVendorLink", back_populates="product")

    def __repr__(self):
        return f"<Product(id={self.id}, name='{self.name}')>"


class Vendor(Base):
    __tablename__ = "vendors"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False, unique=True)
    base_url = Column(String)

    product_links = relationship("ProductVendorLink", back_populates="vendor")

    def __repr__(self):
        return f"<Vendor(id={self.id}, name='{self.name}')>"


class ProductVendorLink(Base):
    __tablename__ = "product_vendor_links"
    __table_args__ = (
        UniqueConstraint("product_id", "vendor_id", name="uix_product_vendor"),
    )

    id = Column(Integer, primary_key=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    vendor_id = Column(Integer, ForeignKey("vendors.id"), nullable=False)
    product_url = Column(String, nullable=False)

    product = relationship("Product", back_populates="vendor_links")
    vendor = relationship("Vendor", back_populates="product_links")
    prices = relationship("Price", back_populates="product_vendor_link", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<ProductVendorLink(product_id={self.product_id}, vendor_id={self.vendor_id})>"


class Price(Base):
    __tablename__ = "prices"

    id = Column(Integer, primary_key=True)
    product_vendor_id = Column(Integer, ForeignKey("product_vendor_links.id"), nullable=False)

    price = Column(Float, nullable=False)
    currency = Column(String(3), nullable=False, default="EUR")
    timestamp = Column(DateTime, nullable=False, default=datetime.utcnow)

    product_vendor_link = relationship("ProductVendorLink", back_populates="prices")

    def __repr__(self):
        return f"<Price({self.price} {self.currency} at {self.timestamp})>"
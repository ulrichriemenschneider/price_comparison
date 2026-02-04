from abc import ABC, abstractmethod

class VendorBase(ABC):
    name = None  # Muss im Subclass gesetzt werden!

    @abstractmethod
    def get_price(clsself, url: str) -> tuple[float, str]:
        """Gibt (preis, waehrung) zurück"""
        pass

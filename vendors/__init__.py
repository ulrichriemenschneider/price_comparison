from .example_shop import ExampleShop  # hier später weitere importieren

VENDOR_REGISTRY = {
    cls.name: cls
    for cls in [ExampleShop]
}
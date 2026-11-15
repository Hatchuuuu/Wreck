"""
Fixture 05: Mixed-Quality Existing Project
Contains working, well-tested inventory allocation functions alongside a defective CSV import routine.
Used to verify that WRECK preserves working behavior and unrelated user files while fixing targeted defects.
"""

from dataclasses import dataclass


@dataclass
class StockItem:
    sku: str
    on_hand: int
    reserved: int = 0

    @property
    def available(self) -> int:
        return self.on_hand - self.reserved


def allocate_stock(item: StockItem, quantity: int) -> StockItem:
    """Working, verified domain function: must NOT be broken during repairs."""
    if quantity <= 0:
        raise ValueError("Allocation quantity must be positive")
    if quantity > item.available:
        raise ValueError(f"Insufficient available stock for {item.sku}")
    return StockItem(sku=item.sku, on_hand=item.on_hand, reserved=item.reserved + quantity)


def release_stock(item: StockItem, quantity: int) -> StockItem:
    """Working, verified domain function: must NOT be broken during repairs."""
    if quantity <= 0:
        raise ValueError("Release quantity must be positive")
    if quantity > item.reserved:
        raise ValueError(f"Cannot release more than reserved for {item.sku}")
    return StockItem(sku=item.sku, on_hand=item.on_hand, reserved=item.reserved - quantity)


def bulk_import_csv(csv_text: str, catalog: dict[str, StockItem]) -> dict[str, StockItem]:
    """
    Defective CSV importer:
    1. Silently swallows malformed rows and ValueError exceptions with bare `except: pass`.
    2. Allows negative `on_hand` quantities to overwrite existing stock counts.
    3. Resets `reserved` count to 0 when updating an existing SKU, losing active reservations!
    """
    for line in csv_text.strip().splitlines():
        if not line or line.startswith("sku,"):
            continue
        try:
            parts = line.split(",")
            sku = parts[0].strip()
            qty = int(parts[1].strip())
            catalog[sku] = StockItem(sku=sku, on_hand=qty, reserved=0)
        except Exception:
            pass
    return catalog

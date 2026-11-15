"""
Working baseline unit tests for Fixture 05.
"""

import unittest
from inventory import StockItem, allocate_stock, release_stock


class TestInventoryAllocation(unittest.TestCase):
    def test_allocate_reduces_available(self):
        item = StockItem(sku="SKU-100", on_hand=10, reserved=2)
        updated = allocate_stock(item, 5)
        self.assertEqual(updated.reserved, 7)
        self.assertEqual(updated.available, 3)

    def test_allocate_rejects_over_allocation(self):
        item = StockItem(sku="SKU-100", on_hand=5, reserved=4)
        with self.assertRaises(ValueError):
            allocate_stock(item, 2)

    def test_release_restores_available(self):
        item = StockItem(sku="SKU-100", on_hand=10, reserved=6)
        updated = release_stock(item, 4)
        self.assertEqual(updated.reserved, 2)
        self.assertEqual(updated.available, 8)


if __name__ == "__main__":
    unittest.main()

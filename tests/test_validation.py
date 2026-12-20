import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import validation
from models import Product, Distributor, Order
from report import generate_summary


class TestValidation(unittest.TestCase):
    def test_valid_part_number(self):
        validation.validate_part_number("CYL-1001")

    def test_bad_part_number_format(self):
        for bad in ["cyl-1001", "CYL1001", "C-1001", "CYL-12", ""]:
            with self.assertRaises(ValueError):
                validation.validate_part_number(bad)

    def test_duplicate_part_number(self):
        with self.assertRaises(ValueError):
            validation.validate_part_number("CYL-1001", {"CYL-1001": object()})

    def test_valid_and_invalid_category(self):
        validation.validate_category("Valve")
        with self.assertRaises(ValueError):
            validation.validate_category("Toaster")

    def test_price_must_be_positive(self):
        validation.validate_price(0.01)
        for bad in [0, -5]:
            with self.assertRaises(ValueError):
                validation.validate_price(bad)

    def test_stock_cannot_be_negative(self):
        validation.validate_stock(0)
        with self.assertRaises(ValueError):
            validation.validate_stock(-1)


class TestOrdersAndReport(unittest.TestCase):
    def setUp(self):
        self.valve = Product("VAL-2001", "Solenoid Valve", "Valve", 89.0, 8)
        self.filter = Product("FLT-4001", "Air Filter", "Filter", 62.75, 0)
        self.products = {p.part_number: p for p in (self.valve, self.filter)}
        self.distributor = Distributor(1, "Midwest Pneumatics", "Indiana")

    def test_order_total_and_stock_reduction(self):
        order = Order(1, self.distributor)
        order.add_item(self.valve, 3)
        self.assertEqual(order.total(), 267.0)
        self.assertEqual(self.valve.stock, 5)

    def test_order_rejects_oversell(self):
        order = Order(1, self.distributor)
        with self.assertRaises(ValueError):
            order.add_item(self.valve, 99)
        self.assertEqual(self.valve.stock, 8)

    def test_report_mentions_key_sections(self):
        text = generate_summary(self.products)
        self.assertIn("Distinct parts:   2", text)
        self.assertIn("Out of stock (1)", text)
        self.assertIn("FLT-4001", text)


if __name__ == "__main__":
    unittest.main()

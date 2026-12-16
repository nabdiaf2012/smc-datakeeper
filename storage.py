import csv
from models import Product
import validation

REQUIRED_COLUMNS = ["part_number", "name", "category", "price", "stock"]


def load_products(path):
    products = {}  # dictionary keyed by part number
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        missing = [c for c in REQUIRED_COLUMNS if c not in (reader.fieldnames or [])]
        if missing:
            raise ValueError(f"CSV is missing columns: {missing}")
        for row in reader:
            validation.validate_part_number(row["part_number"], products)
            validation.validate_category(row["category"])
            price = float(row["price"])
            stock = int(row["stock"])
            validation.validate_price(price)
            validation.validate_stock(stock)
            products[row["part_number"]] = Product(
                row["part_number"], row["name"], row["category"], price, stock
            )
    return products


def save_products(path, products):
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(REQUIRED_COLUMNS)
        for p in products.values():
            writer.writerow([p.part_number, p.name, p.category, p.price, p.stock])
import re

CATEGORIES = {"Cylinder", "Valve", "Fitting", "Filter", "Vacuum"}


def validate_part_number(part_number, existing=None):
    if not re.fullmatch(r"[A-Z]{2,4}-\d{3,5}", part_number):
        raise ValueError("Part number must look like CYL-1001")
    if existing is not None and part_number in existing:
        raise ValueError(f"Duplicate part number: {part_number}")


def validate_category(category):
    if category not in CATEGORIES:
        raise ValueError(f"Category must be one of {sorted(CATEGORIES)}")


def validate_price(price):
    if price <= 0:
        raise ValueError("Price must be greater than 0")


def validate_stock(stock):
    if stock < 0:
        raise ValueError("Stock cannot be negative")
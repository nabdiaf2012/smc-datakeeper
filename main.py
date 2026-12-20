import logging
from pathlib import Path

import validation
from models import Product, Distributor, Order
from report import generate_summary, save_report
from storage import load_products, save_products

BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "data" / "sample_parts.csv"
REPORT_FILE = BASE_DIR / "summary_report.txt"

logging.basicConfig(
    filename=BASE_DIR / "app.log",
    level=logging.ERROR,
    format="%(asctime)s %(levelname)s %(message)s",
)

MENU = """
===== SMC DataKeeper =====
1. View all parts
2. Search for a part
3. Add a part
4. Create a distributor order
5. Generate summary report
6. Save changes to CSV
7. Exit
"""


def view_parts(products):
    if not products:
        print("No parts loaded.")
    for product in products.values():
        print(product)


def search_part(products):
    part_number = input("Part number: ").strip().upper()
    product = products.get(part_number)
    print(product if product else f"No part found with number {part_number}.")


def add_part(products):
    try:
        part_number = input("Part number (e.g. CYL-1001): ").strip().upper()
        validation.validate_part_number(part_number, products)
        name = input("Name: ").strip()
        if not name:
            raise ValueError("Name cannot be empty")
        category = input(f"Category {sorted(validation.CATEGORIES)}: ").strip()
        validation.validate_category(category)
        price = float(input("Price: "))
        validation.validate_price(price)
        stock = int(input("Stock: "))
        validation.validate_stock(stock)
    except ValueError as error:
        print(f"Could not add part: {error}")
        return
    products[part_number] = Product(part_number, name, category, price, stock)
    print(f"Added {part_number}.")


def create_order(products, orders):
    name = input("Distributor name: ").strip()
    region = input("Region: ").strip()
    if not name:
        print("Distributor name cannot be empty.")
        return
    distributor = Distributor(len(orders) + 1, name, region)
    order = Order(len(orders) + 1, distributor)
    print("Enter parts for the order. Leave part number blank to finish.")
    while True:
        part_number = input("Part number: ").strip().upper()
        if not part_number:
            break
        product = products.get(part_number)
        if product is None:
            print(f"No part found with number {part_number}.")
            continue
        try:
            quantity = int(input("Quantity: "))
            if quantity <= 0:
                raise ValueError("Quantity must be greater than 0")
            order.add_item(product, quantity)
            print(f"Added {quantity} x {part_number}.")
        except ValueError as error:
            print(f"Could not add item: {error}")
    if order.items:
        orders.append(order)
        print(f"Order {order.order_id} recorded. Total: ${order.total():,.2f}")
    else:
        print("Order was empty and was not recorded.")


def make_report(products, orders):
    text = generate_summary(products, orders)
    print(text)
    save_report(REPORT_FILE, text)
    print(f"\nReport also saved to {REPORT_FILE.name}")


def main():
    try:
        products = load_products(DATA_FILE)
    except (OSError, ValueError) as error:
        logging.error("Failed to load data: %s", error)
        print(f"Could not load {DATA_FILE.name}: {error}")
        return

    orders = []
    while True:
        print(MENU)
        choice = input("Choose an option (1-7): ").strip()
        try:
            if choice == "1":
                view_parts(products)
            elif choice == "2":
                search_part(products)
            elif choice == "3":
                add_part(products)
            elif choice == "4":
                create_order(products, orders)
            elif choice == "5":
                make_report(products, orders)
            elif choice == "6":
                save_products(DATA_FILE, products)
                print("Changes saved.")
            elif choice == "7":
                print("Goodbye.")
                break
            else:
                print("Please enter a number from 1 to 7.")
        except Exception as error:  # unexpected problem: log it, keep running
            logging.error("Unexpected error: %s", error, exc_info=True)
            print("Something went wrong. Details were written to app.log.")


if __name__ == "__main__":
    main()
from storage import load_products

products = load_products("data/sample_parts.csv")
for product in products.values():
    print(product)
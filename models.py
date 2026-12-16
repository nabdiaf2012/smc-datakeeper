class Product:
    def __init__(self, part_number, name, category, price, stock):
        self.part_number = part_number
        self.name = name
        self.category = category
        self.price = price
        self.stock = stock

    def __str__(self):
        return f"{self.part_number} | {self.name} | {self.category} | ${self.price:.2f} | stock: {self.stock}"


class Distributor:
    def __init__(self, distributor_id, name, region):
        self.distributor_id = distributor_id
        self.name = name
        self.region = region

    def __str__(self):
        return f"{self.distributor_id} | {self.name} | {self.region}"


class Order:
    def __init__(self, order_id, distributor):
        self.order_id = order_id
        self.distributor = distributor
        self.items = []  # list of (Product, quantity) tuples

    def add_item(self, product, quantity):
        if quantity > product.stock:
            raise ValueError(f"Not enough stock for {product.part_number}")
        product.stock -= quantity
        self.items.append((product, quantity))

    def total(self):
        return sum(p.price * q for p, q in self.items)
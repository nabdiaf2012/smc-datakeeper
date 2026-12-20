"""Summary report generation for SMC DataKeeper."""

LOW_STOCK_LIMIT = 10


def generate_summary(products, orders=None):
    """Return a text summary of inventory (and orders, if any)."""
    orders = orders or []
    lines = []
    lines.append("=" * 44)
    lines.append("SMC DATAKEEPER - SUMMARY REPORT")
    lines.append("=" * 44)

    total_units = sum(p.stock for p in products.values())
    total_value = sum(p.price * p.stock for p in products.values())
    lines.append(f"Distinct parts:   {len(products)}")
    lines.append(f"Units in stock:   {total_units}")
    lines.append(f"Inventory value:  ${total_value:,.2f}")

    lines.append("")
    lines.append("Parts by category:")
    by_category = {}
    for p in products.values():
        by_category[p.category] = by_category.get(p.category, 0) + 1
    for category in sorted(by_category):
        lines.append(f"  {category}: {by_category[category]}")

    lines.append("")
    out_of_stock = [p for p in products.values() if p.stock == 0]
    low_stock = [p for p in products.values() if 0 < p.stock < LOW_STOCK_LIMIT]
    lines.append(f"Out of stock ({len(out_of_stock)}):")
    for p in out_of_stock:
        lines.append(f"  {p.part_number} - {p.name}")
    lines.append(f"Low stock, under {LOW_STOCK_LIMIT} ({len(low_stock)}):")
    for p in low_stock:
        lines.append(f"  {p.part_number} - {p.name} ({p.stock} left)")

    lines.append("")
    lines.append(f"Orders recorded this session: {len(orders)}")
    for order in orders:
        lines.append(
            f"  Order {order.order_id} for {order.distributor.name}: "
            f"{len(order.items)} line(s), total ${order.total():,.2f}"
        )
    return "\n".join(lines)


def save_report(path, text):
    with open(path, "w") as f:
        f.write(text + "\n")
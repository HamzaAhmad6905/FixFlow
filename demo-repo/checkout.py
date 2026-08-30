def checkout(subtotal: float, discount: float, tax_rate: float) -> float:
    """Calculate checkout total with discount applied before tax."""
    taxable_total = subtotal - discount
    tax = taxable_total * tax_rate / 100
    return round(taxable_total + tax, 2)

def checkout(subtotal: float, discount: float, tax_rate: float) -> float:
    """Calculate a checkout total. Demo intentionally contains a bug."""
    tax = subtotal * tax_rate / 100
    return round(subtotal + tax - discount, 2)

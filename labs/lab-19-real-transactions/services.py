"""Lab 19 starter: stock moves with the real Django ORM (Django is installed; the database is in-memory SQLite).

Model (real/dispatch/models.py): Stock(sku unique, qty) with a CHECK (qty >= 0) constraint.

reserve(sku, qty) -> bool
    Take qty units with ONE conditional UPDATE (filter + F expression + update()). No SELECT first.
    True when a row changed, False when the sku is missing or stock is too low.
move_stock(src, dst, qty) -> bool
    Subtract from src and add to dst inside transaction.atomic(). True when both rows changed.
    False, with NO change at all, when a row is missing or src would go below zero.
adjust_locked(sku, delta) -> int
    Read the row with select_for_update() INSIDE transaction.atomic(), check the rule, write the new number.
    Return the new quantity. Raise ValueError (and change nothing) when the result would be below zero.
restock_all(delta) -> int
    Add delta to EVERY row with ONE statement. Return the number of rows changed.
"""

from dispatch.models import Stock


def reserve(sku, qty):
    stock = Stock.objects.get(sku=sku)
    if stock.qty < qty:
        return False
    stock.qty -= qty
    stock.save()
    return True


def move_stock(src, dst, qty):
    Stock.objects.filter(sku=src).update(qty=Stock.objects.get(sku=src).qty - qty)
    Stock.objects.filter(sku=dst).update(qty=Stock.objects.get(sku=dst).qty + qty)
    return True


def adjust_locked(sku, delta):
    stock = Stock.objects.get(sku=sku)
    stock.qty += delta
    stock.save()
    return stock.qty


def restock_all(delta):
    n = 0
    for stock in Stock.objects.all():
        stock.qty += delta
        stock.save()
        n += 1
    return n

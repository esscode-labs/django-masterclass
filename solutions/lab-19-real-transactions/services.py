"""Lab 19 reference solution."""

from django.db import IntegrityError, transaction
from django.db.models import F

from dispatch.models import Stock


def reserve(sku, qty):
    return Stock.objects.filter(sku=sku, qty__gte=qty).update(qty=F("qty") - qty) == 1


def move_stock(src, dst, qty):
    try:
        with transaction.atomic():
            if Stock.objects.filter(sku=src).update(qty=F("qty") - qty) != 1:
                raise LookupError(src)
            if Stock.objects.filter(sku=dst).update(qty=F("qty") + qty) != 1:
                raise LookupError(dst)
    except (LookupError, IntegrityError):
        return False
    return True


def adjust_locked(sku, delta):
    with transaction.atomic():
        stock = Stock.objects.select_for_update().get(sku=sku)
        if stock.qty + delta < 0:
            raise ValueError("not enough stock")
        stock.qty += delta
        stock.save(update_fields=["qty"])
        return stock.qty


def restock_all(delta):
    return Stock.objects.update(qty=F("qty") + delta)

"""Lab 19: stock moves with the real Django ORM (pytest-django in a child process)."""

from .real import check_lab

HINTS = {
    "test_reserve_is_one_conditional_update": "Stock.objects.filter(sku=sku, qty__gte=qty).update(qty=F('qty') - qty) returns the number of changed rows; return that == 1",
    "test_move_stock_is_all_or_nothing": "wrap both update() calls in transaction.atomic(); raise when a row count is not 1 and catch it (and IntegrityError) outside the block",
    "test_adjust_locked_locks_inside_atomic": "open `with transaction.atomic():` first, then Stock.objects.select_for_update().get(sku=sku); raise ValueError before writing a negative number",
    "test_restock_all_is_one_statement": "Stock.objects.update(qty=F('qty') + delta) is one statement and returns the row count",
}


def check(d):
    check_lab(d, "test_lab_19.py", HINTS)

"""Lab 20: a query budget with the real Django ORM."""

from .real import check_lab

HINTS = {
    "test_order_feed_is_correct": "return dicts with ref, courier name and the sorted parcel labels, orders sorted by ref",
    "test_order_feed_stays_within_two_queries": "Order.objects.select_related('courier').prefetch_related('parcels'): one join plus one extra query",
    "test_courier_load_is_one_query_and_correct": "Courier.objects.annotate(open=Count('orders', filter=~Q(orders__status='delivered')))",
}


def check(d):
    check_lab(d, "test_lab_20.py", HINTS)

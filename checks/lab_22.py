"""Lab 22: a real DRF viewset, scoped to the logged-in courier."""

from .real import check_lab

HINTS = {
    "test_anonymous_is_refused": "set permission_classes = [permissions.IsAuthenticated] on the viewset",
    "test_list_is_scoped_and_has_explicit_fields": "get_queryset() returns Order.objects.filter(courier__user=self.request.user); fields = ('id', 'ref', 'status')",
    "test_someone_elses_order_is_a_404": "scope get_queryset(): a row outside the queryset is a 404, so its existence does not leak",
    "test_create_sets_the_courier_on_the_server": "perform_create: serializer.save(courier=self.request.user.courier); read_only_fields = ('status',); no 'courier' in fields",
    "test_page_size_is_capped": "a PageNumberPagination subclass with page_size_query_param = 'page_size' and max_page_size = 100, set as pagination_class",
    "test_list_stays_within_three_queries": "a count query and a page query are enough: do not touch related objects in the serializer",
}


def check(d):
    check_lab(d, "test_lab_22.py", HINTS)

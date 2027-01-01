"""Lab 22 starter: a real DRF viewset, scoped to the logged-in courier.

Models (real/dispatch/models.py): Courier(name, user OneToOne related_name="courier"), Order(ref, courier, status, internal_note).

The project default permission is AllowAny on purpose: YOUR code must say what it allows.

Required behaviour:
- anonymous requests are refused (401 or 403)
- a courier lists and opens only their own orders (someone else's order is a 404)
- the serializer has EXPLICIT fields: exactly id, ref, status; status and ref of an existing row are not writable
  through the API for status (status is read-only), and the courier is set on the server, never taken from the body
- the list is paginated, ?page_size= works and is capped at 100
- the list costs at most 3 SQL statements
"""

from rest_framework import serializers, viewsets

from dispatch.models import Order


class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = "__all__"


class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    queryset = Order.objects.all()

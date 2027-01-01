"""Lab 22 reference solution."""

from rest_framework import permissions, serializers, viewsets
from rest_framework.pagination import PageNumberPagination

from dispatch.models import Order


class OrderPagination(PageNumberPagination):
    page_size = 20
    page_size_query_param = "page_size"
    max_page_size = 100


class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ("id", "ref", "status")
        read_only_fields = ("status",)


class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]
    pagination_class = OrderPagination

    def get_queryset(self):
        return Order.objects.filter(courier__user=self.request.user).order_by("id")

    def perform_create(self, serializer):
        serializer.save(courier=self.request.user.courier)

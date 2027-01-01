"""The HTTP API of Rookhill Dispatch (fictional)."""

from rest_framework import serializers, viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Shipment


class ShipmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Shipment
        fields = ["id", "ref", "courier"]


class ShipmentViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = ShipmentSerializer

    def get_queryset(self):
        return Shipment.objects.filter(owner=self.request.user)

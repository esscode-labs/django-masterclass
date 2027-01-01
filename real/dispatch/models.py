from django.conf import settings
from django.db import models


class Courier(models.Model):
    name = models.CharField(max_length=80)
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        null=True,
        on_delete=models.SET_NULL,
        related_name="courier",
    )

    def __str__(self):
        return self.name


class Stock(models.Model):
    sku = models.CharField(max_length=40, unique=True)
    qty = models.IntegerField(default=0)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(qty__gte=0), name="stock_qty_not_negative"
            )
        ]


class Order(models.Model):
    ref = models.CharField(max_length=40, unique=True)
    courier = models.ForeignKey(
        Courier, on_delete=models.PROTECT, related_name="orders"
    )
    status = models.CharField(max_length=20, default="new")
    internal_note = models.TextField(blank=True)


class Parcel(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="parcels")
    label = models.CharField(max_length=40)


class ProcessedEvent(models.Model):
    key = models.CharField(max_length=120, unique=True)

"""Rookhill Dispatch (fictional). Models of the capstone project. Nothing to fix here."""

from django.conf import settings
from django.db import models


class Courier(models.Model):
    name = models.CharField(max_length=80)


class Shipment(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    courier = models.ForeignKey(Courier, on_delete=models.PROTECT, null=True)
    ref = models.CharField(max_length=40)
    seen = models.BooleanField(default=False)


class Event(models.Model):
    shipment = models.ForeignKey(Shipment, on_delete=models.CASCADE)
    kind = models.CharField(max_length=40)

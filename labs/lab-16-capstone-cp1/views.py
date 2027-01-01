"""Thin views: read with a selector, act with a service, render."""

from django.http import JsonResponse

from .models import Shipment


def shipment_list(request):
    rows = Shipment.objects.filter(owner=request.user)
    return JsonResponse({"shipments": [s.ref for s in rows]})

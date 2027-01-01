"""Thin views: read with a selector, act with a service, render."""

from django.http import JsonResponse

from .selectors import list_shipments


def shipment_list(request):
    rows = list_shipments(request.user)
    return JsonResponse({"shipments": [ref for _id, ref, _courier in rows]})

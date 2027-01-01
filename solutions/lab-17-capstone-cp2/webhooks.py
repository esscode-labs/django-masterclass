"""Incoming webhooks of the fictional carrier Rookhill Dispatch talks to."""

import json

from django.http import HttpResponse

from .models import Event
from .signing import handle_once, verify_signature


def receive(request):
    if not verify_signature(request.headers.get("X-Signature", ""), request.body):
        return HttpResponse(status=400)
    payload = json.loads(request.body)
    handle_once(payload["id"], lambda: Event.objects.create(shipment_id=payload["shipment"], kind=payload["type"]))
    return HttpResponse(status=200)

"""Incoming webhooks of the fictional carrier Rookhill Dispatch talks to."""

import json

from django.http import HttpResponse

from .models import Event
from .signing import handle_once, verify_signature


def receive(request):
    payload = json.loads(request.body)
    Event.objects.create(shipment_id=payload["shipment"], kind=payload["type"])
    return HttpResponse(status=200)

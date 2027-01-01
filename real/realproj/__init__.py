"""The real-Django layer: a small project the real labs run against (Django, DRF and Celery are installed)."""

from .celery_app import app as celery_app

__all__ = ["celery_app"]

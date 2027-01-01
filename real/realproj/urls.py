from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .labload import load

router = DefaultRouter()
router.register("orders", load("api.py").OrderViewSet, basename="order")
urlpatterns = [path("api/", include(router.urls))]

from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    ChecklistItemViewSet,
    ChecklistLogViewSet,
    UncheckedReasonViewSet,
)

router = DefaultRouter()
router.register(r"checklist-items", ChecklistItemViewSet, basename="checklist-item")
router.register(r"checklist-logs", ChecklistLogViewSet, basename="checklist-log")
router.register(r"unchecked-reasons", UncheckedReasonViewSet, basename="unchecked-reason")

urlpatterns = [
    path("", include(router.urls)),
]

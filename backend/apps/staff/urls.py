from django.urls import re_path

from .views import AttendanceCreateView, AttendanceLogViewSet, AttendanceMeView

urlpatterns = [
    # /api/v1/attendance
    re_path(r"^attendance/?$", AttendanceCreateView.as_view(), name="attendance-create"),
    # /api/v1/attendance/me
    re_path(r"^attendance/me/?$", AttendanceMeView.as_view(), name="attendance-me"),
    # /api/v1/attendance/{id} (스펙: PATCH)
    re_path(
        r"^attendance/(?P<pk>[0-9]+)/?$",
        AttendanceLogViewSet.as_view({"patch": "partial_update"}),
        name="attendance-detail",
    ),
]

from django.urls import re_path

from .views import NoticeViewSet

urlpatterns = [
    # /api/v1/notices
    re_path(
        r"^notices/?$",
        NoticeViewSet.as_view({"get": "list", "post": "create"}),
        name="notice-list-create",
    ),
    # /api/v1/notices/{id}
    re_path(
        r"^notices/(?P<pk>[0-9]+)/?$",
        NoticeViewSet.as_view(
            {"get": "retrieve", "put": "update", "delete": "destroy"}
        ),
        name="notice-detail",
    ),
    # /api/v1/notices/{id}/read
    re_path(
        r"^notices/(?P<pk>[0-9]+)/read/?$",
        NoticeViewSet.as_view({"post": "mark_read"}),
        name="notice-read",
    ),
    # /api/v1/notices/{id}/stats
    re_path(
        r"^notices/(?P<pk>[0-9]+)/stats/?$",
        NoticeViewSet.as_view({"get": "stats"}),
        name="notice-stats",
    ),
]

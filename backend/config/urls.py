from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/notices/", include("apps.notices.urls")),
    path("api/curriculum/", include("apps.curriculum.urls")),
    path("api/operations/", include("apps.operations.urls")),
    path("api/staff/", include("apps.staff.urls")),
]

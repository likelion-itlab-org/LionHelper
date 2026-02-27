from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    # v1 API 엔드포인트
    path("api/v1/auth/", include("apps.accounts.urls")),
    path("api/v1/", include("apps.notices.urls")),
    path("api/v1/", include("apps.curriculum.urls")),
    path("api/v1/", include("apps.operations.urls")),
    path("api/v1/", include("apps.staff.urls")),
]

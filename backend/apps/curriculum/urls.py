from django.urls import re_path

from .views import CourseViewSet, TraineeIssueViewSet

urlpatterns = [
    # /api/v1/courses
    re_path(
        r"^courses/?$",
        CourseViewSet.as_view({"get": "list", "post": "create"}),
        name="course-list-create",
    ),
    # /api/v1/courses/{id}
    re_path(
        r"^courses/(?P<pk>[0-9]+)/?$",
        CourseViewSet.as_view(
            {"get": "retrieve", "put": "update", "delete": "destroy"}
        ),
        name="course-detail",
    ),
    # /api/v1/trainees/issues
    re_path(
        r"^trainees/issues/?$",
        TraineeIssueViewSet.as_view({"get": "list", "post": "create"}),
        name="trainee-issue-list-create",
    ),
    # /api/v1/trainees/issues/{id} (스펙: PATCH)
    re_path(
        r"^trainees/issues/(?P<pk>[0-9]+)/?$",
        TraineeIssueViewSet.as_view({"patch": "partial_update"}),
        name="trainee-issue-detail",
    ),
]

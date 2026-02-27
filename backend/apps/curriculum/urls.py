from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import CourseViewSet, TraineeIssueViewSet

router = DefaultRouter()
router.register(r"courses", CourseViewSet, basename="course")
router.register(r"trainee-issues", TraineeIssueViewSet, basename="trainee-issue")

urlpatterns = [
    path("", include(router.urls)),
]

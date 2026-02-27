from rest_framework import mixins, viewsets

from apps.accounts.permissions import IsManagerOrHigher

from .models import Course, TraineeIssue
from .serializers import CourseSerializer, TraineeIssueSerializer


class CourseViewSet(viewsets.ModelViewSet):
    """교육 과정 CRUD. Manager 이상 쓰기."""

    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [IsManagerOrHigher]

    def perform_destroy(self, instance: Course):
        # Soft Delete
        instance.is_deleted = True
        instance.save(update_fields=["is_deleted"])


class TraineeIssueViewSet(
    mixins.CreateModelMixin,
    mixins.ListModelMixin,
    mixins.UpdateModelMixin,
    viewsets.GenericViewSet,
):
    """훈련생 이슈 C/R/U만. created_by는 요청 사용자로 자동 설정."""

    serializer_class = TraineeIssueSerializer
    permission_classes = [IsManagerOrHigher]

    def get_queryset(self):
        return TraineeIssue.objects.select_related("course", "created_by")

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

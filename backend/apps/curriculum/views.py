from rest_framework import viewsets

from apps.accounts.permissions import IsManagerOrReadOnly

from .models import Course, TraineeIssue
from .serializers import CourseSerializer, TraineeIssueSerializer


class CourseViewSet(viewsets.ModelViewSet):
    """교육 과정 CRUD. Manager 이상 쓰기."""

    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [IsManagerOrReadOnly]


class TraineeIssueViewSet(viewsets.ModelViewSet):
    """훈련생 이슈 C/R/U만 (삭제 불가). created_by는 요청 사용자로 자동 설정."""

    serializer_class = TraineeIssueSerializer
    permission_classes = [IsManagerOrReadOnly]

    def get_queryset(self):
        return TraineeIssue.objects.select_related("course", "created_by")

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    def destroy(self, request, *args, **kwargs):
        from rest_framework.exceptions import MethodNotAllowed

        raise MethodNotAllowed("DELETE", "훈련생 이슈는 삭제할 수 없습니다.")

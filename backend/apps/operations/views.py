from rest_framework import viewsets
from rest_framework.exceptions import MethodNotAllowed

from apps.accounts.permissions import IsManagerOrReadOnly

from .models import ChecklistItem, ChecklistLog, UncheckedReason
from .serializers import (
    ChecklistItemSerializer,
    ChecklistLogSerializer,
    UncheckedReasonSerializer,
)


class ChecklistItemViewSet(viewsets.ModelViewSet):
    """체크리스트 항목 CRUD. Manager 이상."""

    queryset = ChecklistItem.objects.all()
    serializer_class = ChecklistItemSerializer
    permission_classes = [IsManagerOrReadOnly]


class ChecklistLogViewSet(viewsets.ModelViewSet):
    """체크리스트 수행 로그. user는 요청 사용자로 자동 설정."""

    serializer_class = ChecklistLogSerializer
    permission_classes = [IsManagerOrReadOnly]

    def get_queryset(self):
        return ChecklistLog.objects.select_related("item", "course", "user")

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class UncheckedReasonViewSet(viewsets.ModelViewSet):
    """미체크 사유 C/R/U만 (삭제 불가)."""

    serializer_class = UncheckedReasonSerializer
    permission_classes = [IsManagerOrReadOnly]

    def get_queryset(self):
        return UncheckedReason.objects.select_related("course", "item")

    def destroy(self, request, *args, **kwargs):
        raise MethodNotAllowed("DELETE", "미체크 사유는 삭제할 수 없습니다.")

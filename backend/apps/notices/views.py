from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from apps.accounts.permissions import IsManagerOrReadOnly

from .models import Notice, NoticeRead
from .serializers import (
    NoticeCreateUpdateSerializer,
    NoticeDetailSerializer,
    NoticeListSerializer,
    NoticeReadSerializer,
)


class NoticeViewSet(viewsets.ModelViewSet):
    """공지사항 CRUD. 작성자/팀명은 요청이 아닌 세션 사용. Manager 이상 쓰기."""

    permission_classes = [IsManagerOrReadOnly]

    def get_queryset(self):
        return Notice.objects.select_related("author").prefetch_related("files", "links")

    def get_serializer_class(self):
        if self.action in ("create", "update", "partial_update"):
            return NoticeCreateUpdateSerializer
        if self.action == "retrieve":
            return NoticeDetailSerializer
        return NoticeListSerializer

    def perform_create(self, serializer):
        # author, team_name은 serializer.create 내부에서 request.user 기반으로 설정
        serializer.save()

    @action(detail=True, methods=["post"], url_path="read")
    def mark_read(self, request, pk=None):
        """현재 사용자 읽음 처리 (idempotent)."""
        notice = self.get_object()
        NoticeRead.objects.get_or_create(notice=notice, user=request.user)
        return Response({"status": "ok"})

    @action(detail=False, methods=["get"], url_path="my-reads")
    def my_reads(self, request):
        """현재 사용자가 읽은 공지 ID 목록 (선택)."""
        read_ids = NoticeRead.objects.filter(user=request.user).values_list(
            "notice_id", flat=True
        )
        return Response({"read_notice_ids": list(read_ids)})

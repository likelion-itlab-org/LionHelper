from django.db.models import Count
from rest_framework import permissions, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from apps.accounts.permissions import IsAdminOrHigher, IsUserOrHigher

from .models import Notice, NoticeRead
from .serializers import (
    NoticeCreateUpdateSerializer,
    NoticeDetailSerializer,
    NoticeListSerializer,
    NoticeReadSerializer,
)


class NoticeViewSet(viewsets.ModelViewSet):
    """공지사항 CRUD 및 읽음/통계."""

    def get_queryset(self):
        return (
            Notice.objects.select_related("author")
            .prefetch_related("files", "links")
            .order_by("-created_at")
        )

    def get_permissions(self):
        # API.mdc 권한 매핑
        # - 목록: Guest+
        # - 상세: User+
        # - 작성/수정/삭제: Admin+
        # - 읽음 처리: User+
        # - 읽음 통계: Admin+
        if self.action == "list":
            return [permissions.AllowAny()]
        if self.action in ("retrieve", "mark_read"):
            return [IsUserOrHigher()]
        if self.action in ("create", "update", "partial_update", "destroy", "stats"):
            return [IsAdminOrHigher()]
        return super().get_permissions()

    def get_serializer_class(self):
        if self.action in ("create", "update", "partial_update"):
            return NoticeCreateUpdateSerializer
        if self.action == "retrieve":
            return NoticeDetailSerializer
        return NoticeListSerializer

    def perform_create(self, serializer):
        # author, team_name은 serializer.create 내부에서 request.user 기반으로 설정
        serializer.save()

    def perform_destroy(self, instance: Notice):
        # Soft Delete
        instance.is_deleted = True
        instance.save(update_fields=["is_deleted"])

    @action(detail=True, methods=["post"], url_path="read")
    def mark_read(self, request, pk=None):
        """현재 사용자 읽음 처리 (idempotent)."""
        notice = self.get_object()
        NoticeRead.objects.get_or_create(notice=notice, user=request.user)
        return Response({"status": "ok"})

    @action(detail=True, methods=["get"], url_path="stats")
    def stats(self, request, pk=None):
        """읽음 통계 조회 (팀별 비율 + 사용자별 확인 시간)."""
        notice = self.get_object()

        reads = (
            NoticeRead.objects.filter(notice=notice)
            .select_related("user")
            .order_by("-read_at")
        )

        read_users = [
            {
                "user_id": r.user_id,
                "username": getattr(r.user, "username", ""),
                "team_name": getattr(r.user, "team_name", "") or "",
                "read_at": r.read_at,
            }
            for r in reads
        ]

        # 팀(=team_name)을 부서 대체로 사용
        team_counts = (
            reads.values("user__team_name")
            .annotate(read_count=Count("id"))
            .order_by("-read_count")
        )
        total_reads = reads.count()
        by_team = [
            {
                "team_name": row["user__team_name"] or "",
                "read_count": row["read_count"],
                "read_ratio": (row["read_count"] / total_reads) if total_reads else 0.0,
            }
            for row in team_counts
        ]

        return Response(
            {
                "notice_id": notice.id,
                "total_reads": total_reads,
                "by_team": by_team,
                "reads": read_users,
            }
        )

    @action(detail=False, methods=["get"], url_path="my-reads")
    def my_reads(self, request):
        """현재 사용자가 읽은 공지 ID 목록 (선택)."""
        read_ids = NoticeRead.objects.filter(user=request.user).values_list(
            "notice_id", flat=True
        )
        return Response({"read_notice_ids": list(read_ids)})

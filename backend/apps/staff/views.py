from django.utils import timezone
from rest_framework import status, viewsets
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.accounts.permissions import IsInstructorOrHigher

from .models import AttendanceLog
from .serializers import AttendanceLogSerializer


class AttendanceCreateView(APIView):
    """
    POST /api/v1/attendance
    Instructor+ 출근/퇴근 기록 생성(토글 방식).
    - 미퇴근 기록이 있으면 check_out_at 기록
    - 없으면 새 기록 생성(check_in_at 기록)
    """

    permission_classes = [IsInstructorOrHigher]

    def post(self, request):
        now = timezone.now()
        last_open = (
            AttendanceLog.objects.filter(user=request.user, check_in_at__isnull=False, check_out_at__isnull=True)
            .order_by("-check_in_at")
            .first()
        )

        if last_open:
            last_open.check_out_at = now
            last_open.save(update_fields=["check_out_at"])
            return Response(AttendanceLogSerializer(last_open).data, status=status.HTTP_200_OK)

        log = AttendanceLog.objects.create(user=request.user, check_in_at=now)
        return Response(AttendanceLogSerializer(log).data, status=status.HTTP_201_CREATED)


class AttendanceMeView(APIView):
    """
    GET /api/v1/attendance/me
    Instructor+ 본인 근태 조회.
    """

    permission_classes = [IsInstructorOrHigher]

    def get(self, request):
        qs = AttendanceLog.objects.filter(user=request.user).order_by("-check_in_at", "-id")
        return Response(AttendanceLogSerializer(qs, many=True).data)


class AttendanceLogViewSet(viewsets.ModelViewSet):
    """
    PATCH /api/v1/attendance/{id}
    Instructor+ 오기입 수정(본인 기록만).
    """

    serializer_class = AttendanceLogSerializer
    permission_classes = [IsInstructorOrHigher]
    http_method_names = ["patch", "head", "options"]

    def get_queryset(self):
        return AttendanceLog.objects.filter(user=self.request.user).select_related("user")

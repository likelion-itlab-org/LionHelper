from rest_framework import viewsets

from apps.accounts.permissions import IsLecturerOrHigher

from .models import AttendanceLog
from .serializers import AttendanceLogSerializer


class AttendanceLogViewSet(viewsets.ModelViewSet):
    """강사 근태 로그. Lecturer 이상 접근."""

    queryset = AttendanceLog.objects.select_related("user")
    serializer_class = AttendanceLogSerializer
    permission_classes = [IsLecturerOrHigher]

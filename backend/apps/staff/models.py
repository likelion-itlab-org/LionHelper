"""
강사진 근태 로그.
"""

from django.conf import settings
from django.db import models


class AttendanceLog(models.Model):
    """출퇴근 및 상태 기록."""

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="attendance_logs",
    )
    check_in_at = models.DateTimeField(null=True)
    check_out_at = models.DateTimeField(null=True)
    status = models.CharField(max_length=20, default="정상")

    class Meta:
        verbose_name = "근태 로그"
        verbose_name_plural = "근태 로그"

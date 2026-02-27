"""
체크리스트 항목, 수행 로그, 미체크 사유 모델.
미체크 사유(UncheckedReason)는 C/R/U만 가능(삭제 불가).
"""

from django.conf import settings
from django.db import models

from apps.core.models import BaseModel
from apps.curriculum.models import Course


class ChecklistItem(models.Model):
    """체크리스트 항목(매일/매주 등 빈도, 모집/수료 등 단계, 대상 권한 레벨)."""

    task_name = models.CharField(max_length=200)
    frequency_type = models.CharField(max_length=20)  # 매일, 매주 등
    stage_type = models.CharField(max_length=20)  # 모집, 수료 등
    target_role = models.IntegerField()  # 수행 대상 권한 레벨

    class Meta:
        verbose_name = "체크리스트 항목"
        verbose_name_plural = "체크리스트 항목"


class ChecklistLog(models.Model):
    """체크리스트 수행 여부 및 시각."""

    item = models.ForeignKey(
        ChecklistItem,
        on_delete=models.CASCADE,
        related_name="logs",
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="checklist_logs",
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="checklist_logs",
    )
    is_checked = models.BooleanField(default=False)
    performed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "체크리스트 로그"
        verbose_name_plural = "체크리스트 로그"


class UncheckedReason(BaseModel):
    """미체크 사유 및 조치 계획. 삭제 불가, C/R/U만 허용."""

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="unchecked_reasons",
    )
    item = models.ForeignKey(
        ChecklistItem,
        on_delete=models.CASCADE,
        related_name="unchecked_reasons",
    )
    description = models.TextField()
    action_plan = models.TextField()
    deadline = models.DateField()
    resolved = models.BooleanField(default=False)

    class Meta:
        verbose_name = "미체크 사유"
        verbose_name_plural = "미체크 사유"

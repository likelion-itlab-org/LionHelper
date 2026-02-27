"""
교육 과정 및 훈련생 이슈 모델.
훈련생 이슈는 C/R/U만 가능(삭제 불가).
"""

from django.conf import settings
from django.db import models

from apps.core.models import BaseModel


class Course(BaseModel):
    """교육 과정."""

    course_name = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField()
    dept = models.CharField(max_length=50)
    manager = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="managed_courses",
    )

    class Meta:
        verbose_name = "교육 과정"
        verbose_name_plural = "교육 과정"


class TraineeIssue(BaseModel):
    """훈련생 이슈. 삭제 불가, C/R/U만 허용."""

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="trainee_issues",
    )
    trainee_name = models.CharField(max_length=50)
    content = models.TextField()
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="created_trainee_issues",
    )

    class Meta:
        verbose_name = "훈련생 이슈"
        verbose_name_plural = "훈련생 이슈"

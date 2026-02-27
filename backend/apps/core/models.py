"""
공통 추상 베이스 모델 및 매니저.
모든 핵심 모델에 생성일, 수정일, Soft Delete 로직을 제공합니다.
"""

from django.db import models


class ActiveManager(models.Manager):
    """삭제되지 않은 레코드만 기본 조회에 포함하는 매니저."""

    def get_queryset(self):
        return super().get_queryset().filter(is_deleted=False)


class BaseModel(models.Model):
    """생성/수정 시각 및 Soft Delete 필드를 갖는 추상 베이스 모델."""

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_deleted = models.BooleanField(default=False, db_index=True)

    objects = ActiveManager()
    all_objects = models.Manager()

    class Meta:
        abstract = True

"""
공지사항, 첨부파일, 링크, 읽음 확인 모델.
유형은 JSONField로 다중 선택 지원, 읽음은 through 모델로 관리합니다.
"""

from django.conf import settings
from django.db import models

from apps.core.models import BaseModel


class Notice(BaseModel):
    """공지사항. 작성자/팀명은 세션 기반 자동 저장, types는 JSONField."""

    title = models.CharField(max_length=255)
    content = models.TextField()
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="notices",
    )
    team_name = models.CharField(max_length=50)  # 작성 시점 팀명 고정

    # 별도 유형 테이블 없이 JSONField (다중 유형 선택)
    types = models.JSONField(default=list)

    read_by = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        through="NoticeRead",
        related_name="read_notices",
        blank=True,
    )

    class Meta:
        verbose_name = "공지사항"
        verbose_name_plural = "공지사항"


class NoticeFile(models.Model):
    """공지 첨부파일. 공지당 최대 10개, 개당 1GB, 확장자 제한은 유효성에서 처리."""

    notice = models.ForeignKey(
        Notice,
        on_delete=models.CASCADE,
        related_name="files",
    )
    file = models.FileField(upload_to="notices/%Y/%m/")
    file_name = models.CharField(max_length=255)
    ext = models.CharField(max_length=10)

    class Meta:
        verbose_name = "공지 첨부파일"
        verbose_name_plural = "공지 첨부파일"


class NoticeLink(models.Model):
    """공지 링크. 링크명 2~50자, 공지당 최대 10개."""

    notice = models.ForeignKey(
        Notice,
        on_delete=models.CASCADE,
        related_name="links",
    )
    link_name = models.CharField(max_length=50)
    url = models.URLField()

    class Meta:
        verbose_name = "공지 링크"
        verbose_name_plural = "공지 링크"


class NoticeRead(models.Model):
    """공지 읽음 확인 through 모델."""

    notice = models.ForeignKey(Notice, on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    read_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("notice", "user")
        verbose_name = "공지 읽음"
        verbose_name_plural = "공지 읽음"

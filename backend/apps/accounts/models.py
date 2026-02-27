"""
커스텀 User 모델.
권한 레벨(role_level)을 정수형 상수로 관리하여 DRF Permission과 연동합니다.
"""

from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """권한 레벨 및 팀 정보를 갖는 커스텀 사용자 모델."""

    class Role(models.IntegerChoices):
        MASTER = 9999, "전체 관리자"
        ADMIN = 8888, "행정 관리자"
        MANAGER = 7777, "교육 운영 매니저"
        LECTURER = 6666, "강사"
        INSTRUCTOR = 5555, "보조강사"
        USER = 3333, "일반 사용자"
        GUEST = 1111, "게스트"

    role_level = models.IntegerField(choices=Role.choices, default=Role.GUEST)
    team_name = models.CharField(max_length=50, blank=True)

    def is_at_least(self, role_name: str) -> bool:
        """요청한 역할 이상인지 판단 (역할 이름 문자열 사용)."""
        return self.role_level >= getattr(self.Role, role_name.upper())
